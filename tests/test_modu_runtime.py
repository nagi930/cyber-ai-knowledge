"""Run the pinned runtime without contacting a server or loading model weights."""
import asyncio
from copy import deepcopy
from importlib.util import find_spec
import json
import unittest
from unittest.mock import patch

if find_spec("moduagent") is None:
    raise unittest.SkipTest("optional runtime, install requirements-moduagent.txt")

from moduagent import Agent, ToolCall, VLLMClient
from moduagent.testing import ScriptedModel

from claim_review import READING
from examples.claim_check import REQUEST, example_answer
from knowledge import Knowledge
from modu_runtime import read_claims, run_l4


class OfflineTransport:
    def __init__(self, reply):
        self.reply, self.calls = reply, []

    async def post_json(self, url, **kwargs):
        self.calls.append(kwargs["json"])
        return {"choices":[{"message":{"role":"assistant","content":self.reply}, "finish_reason":"stop"}]}

    def client(self):
        return VLLMClient(model="offline", base_url="http://offline.invalid/v1", transport=self)


class Runtime(unittest.TestCase):
    def setUp(self):
        self.kb = Knowledge("review")
        self.answer = example_answer(self.kb.call("claim_material", REQUEST))
        self.reply = json.dumps(self.answer)
        self.extraction = json.dumps(dict(self.answer, application=[]))
        self.verification = dict(self.answer, application=[], checks=[dict(unit="D1", source_unit=self.answer["claims"][0]["proof"][0]["source_unit"],
                                  scenario="의미를 유지한 이동", result="기존 ID를 유지한다.", outcome="agree")])

    def test_runtime_l4_call_and_allowlist(self):
        calls = []
        def first(req):
            calls.append(req)
            return ToolCall("lookup", "claim_material", REQUEST)
        def finish(req):
            calls.append(req)
            return "원문 대조"
        model = ScriptedModel(first,finish)
        result = asyncio.run(run_l4(self.kb, "검토", model=model))
        model.assert_exhausted()
        self.assertEqual(calls[0].messages[0].content,self.kb.start()["system"])
        self.assertEqual([t.name for t in calls[0].tools], self.kb.tools)
        self.assertNotIn("preview_change", self.kb.tools)
        evidence = json.loads(calls[1].messages[-1].content)["value"]
        self.assertEqual(evidence,self.kb.call("claim_material", REQUEST))
        self.assertEqual(result["output"],"원문 대조")
        self.assertTrue(result["review_required"])

    def test_worker_has_no_tools(self):
        requests = []
        def done(req):
            requests.append(req)
            return "확인"
        asyncio.run(run_l4(self.kb,"검토",model=ScriptedModel(done),prefetch={"claim_input": REQUEST}))
        self.assertFalse(requests[0].tools)
        self.assertEqual(json.loads(requests[0].messages[-1].content)["context"]["claim_material"],
                         self.kb.call("claim_material",REQUEST))

    def test_all_four_l4_tasks_start(self):
        for name in ["register", "review", "revise", "design"]:
            kb = Knowledge(name)
            result = asyncio.run(run_l4(kb, "안내", model=ScriptedModel("확인")))
            self.assertEqual(result["task"],kb.entry["id"])

    def test_two_blind_vllm_requests(self):
        a,b = OfflineTransport(self.reply),OfflineTransport(self.reply)
        with patch("modu_runtime.Agent.run", autospec=True, side_effect=Agent.run) as runs:
            report = asyncio.run(read_claims(self.kb,REQUEST,extractor=a.client(),reviewer=b.client()))
        self.assertEqual(report["status"],"candidate",report["problems"])
        self.assertEqual(len({c.kwargs["session_id"] for c in runs.call_args_list}),2)
        self.assertTrue(all(not c.kwargs["store_history"] for c in runs.call_args_list))
        for transport in (a,b):
            request, = transport.calls
            self.assertNotIn("tools",request)
            self.assertEqual(request["response_format"]["json_schema"]["schema"],READING)
            self.assertEqual([m["role"] for m in request["messages"]],["system","user"])
            self.assertEqual(json.loads(request["messages"][1]["content"]), report["material"])
        self.assertNotEqual(a.calls[0]["messages"][0], b.calls[0]["messages"][0])

    def test_mixed_material_blocked_before_model_call(self):
        model = ScriptedModel()
        with self.assertRaisesRegex(ValueError, "conflicting claim inputs"):
            asyncio.run(run_l4(self.kb, "대조", model=model, claim_input=REQUEST,
                               prefetch={"claim_input":{"id":"KM-ID"}}))
        self.assertEqual(model.calls, 0)

    def test_disagreement_prevents_proposal(self):
        changed=deepcopy(self.verification)
        changed["claims"][0]["proof"].pop()
        proposer=ScriptedModel()
        report=asyncio.run(run_l4(self.kb,"대조",model=proposer,claim_input=REQUEST,
                                  extractor=ScriptedModel(self.extraction), reviewer=ScriptedModel(json.dumps(changed))))
        self.assertEqual(report["status"],"needs_review")
        self.assertEqual(report["review"]["problems"][0]["fields"],["condition"])
        self.assertNotIn("output",report)
        self.assertEqual(proposer.calls,0)

    def test_agreement_reaches_l4_without_transcripts(self):
        calls=[]
        def finish(req):
            calls.append(req)
            return "제안"
        result=asyncio.run(run_l4(self.kb,"대조",model=ScriptedModel(finish),claim_input=REQUEST,
                                  extractor=ScriptedModel(self.extraction),reviewer=ScriptedModel(json.dumps(self.verification))))
        review = json.loads(calls[0].messages[-1].content)["claim_review"]
        self.assertNotIn("readings",review)
        self.assertEqual(review["status"],"candidate")
        self.assertEqual(result["status"],"proposal")
        self.assertTrue(result["review_required"])

    def test_reject_shared_client_and_invalid_json(self):
        client=ScriptedModel()
        with self.assertRaisesRegex(ValueError,"separate"):
            asyncio.run(read_claims(self.kb, REQUEST, extractor=client, reviewer=client))
        for invalid in ["not JSON", '{"claims":[],' + self.reply[1:]]:
            report=asyncio.run(read_claims(self.kb,REQUEST,extractor=ScriptedModel(invalid),
                                            reviewer=ScriptedModel(self.reply)))
            self.assertEqual(report["status"],"needs_review")
            self.assertEqual(report["problems"][0]["role"],"extract")
