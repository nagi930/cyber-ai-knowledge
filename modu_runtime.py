"""Optional ModuAgent integration. Clients and deployment policy belong to the caller."""
import asyncio
import json
from uuid import uuid4

from moduagent import Agent, RunLimits, TextOutputCodec, ToolSchema

from agent import check_args
from claim_review import analyze
from taxonomy import check


class KnowledgeTool:
    """Adapt the existing closed JSON schema without inferring new tool permissions."""
    idempotent = True
    side_effect_level = "read"
    timeout_seconds = 20.0
    max_result_bytes = 512_000

    def __init__(self, kb, spec):
        self.kb = kb
        self.schema = ToolSchema(**spec)
        self.name = self.schema.name
        self.description = self.schema.description

    def validate_arguments(self, arguments):
        args = dict(arguments)
        check_args(self.schema.parameters, args)
        return args

    async def invoke(self, arguments, context=None):
        return await asyncio.to_thread(self.kb.call, self.name, self.validate_arguments(arguments))


def unique_fields(pairs):
    result = dict(pairs)
    check(len(result) == len(pairs), "duplicate JSON field")
    return result


class ReadingCodec(TextOutputCodec):
    def __init__(self, spec):
        self.spec = spec

    def schema(self):
        return self.spec

    def decode(self, response):
        data = json.loads(super().decode(response), object_pairs_hook=unique_fields)
        check_args(self.spec, data)
        return data


async def _run(model, role, instructions, payload, tools=(), output=None):
    agent = Agent.create(name=role, model=model, instructions=instructions, tools=tools,
                         output=output, tool_trace_mode="off", finalization_mode="disabled",
                         limits=RunLimits(max_steps=12, max_tool_calls=16 if tools else 1,
                                          max_model_turns=16 if tools else 1, timeout_seconds=120))
    result = await agent.run(json.dumps(payload, ensure_ascii=False), session_id=uuid4().hex,
                             store_history=False)
    return result.unwrap()


async def read_claims(kb, request, *, extractor, reviewer):
    """Run two tool-free sessions. A separate client need not mean a different model."""
    check(extractor is not reviewer, "use separate model clients")

    def reader(client, role):
        async def read(prompt, material, spec):
            return await _run(client, role, prompt, material, output=ReadingCodec(spec))
        return read
    return await analyze(kb, request, reader(extractor, "extract"), reader(reviewer, "verify"))


async def run_l4(kb, question, *, model, prefetch=None, claim_input=None, extractor=None, reviewer=None):
    """Run one selected L4. A blocked reading cannot be overruled by model prose."""
    if claim_input is not None and prefetch is not None and "claim_input" in prefetch:
        check(prefetch["claim_input"] == claim_input, "conflicting claim inputs")
        prefetch = {k: v for k, v in prefetch.items() if k != "claim_input"}
    packet = kb.start() if prefetch is None else kb.prefetch(**prefetch)
    check(packet["readiness"]["ready"], "task not ready")
    payload = {"request": question}
    if prefetch is not None:
        payload["context"] = {k: v for k, v in packet.items() if k not in ("system", "tools")}
    result = {"task": packet["id"], "review_required": True}
    if claim_input is not None:
        check(extractor is not None and reviewer is not None, "two model clients required")
        review = await read_claims(kb, claim_input, extractor=extractor, reviewer=reviewer)
        result["review"] = review
        if review["status"] != "candidate":
            return {**result, "status": "needs_review"}
        payload["claim_review"] = {k: v for k, v in review.items() if k != "readings"}
    tools = [KnowledgeTool(kb, spec) for spec in packet["tools"]]
    output = await _run(model, packet["id"], packet["system"], payload, tools=tools)
    return {**result, "status": "proposal", "output": output}
