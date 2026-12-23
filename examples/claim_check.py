"""Run a public draft through ModuAgent. The default is fully offline."""
import argparse
import asyncio
from copy import deepcopy
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from knowledge import Knowledge
from modu_runtime import read_claims
from moduagent import VLLMClient
from moduagent.testing import ScriptedModel

REQUEST = {"text": "파일을 옮겨도 같은 의미를 유지하면 ID를 보존한다.", "source_ids": ["SRC-RECORD"]}


def example_answer(material):
    """A hand-authored response for the demo only. Resolve the source ID from the literal."""
    units = material["sources"][0]["units"]
    target, = [key for key, row in units.items() if row["text"] == REQUEST["text"]]

    def support(role, quote):
        return dict(role=role, unit="D1", quote=quote, source_unit=target, source_quote=quote)
    return dict(claims=[dict(
        subject="문서", property="ID 유지", scope="파일을 옮겨도 같은 의미를 유지하면",
        value="ID를 보존한다", mode="obligation",
        proof=[support("statement","ID를 보존한다"), support("condition","파일을 옮겨도 같은 의미를 유지하면")])],
        context=[dict(units=[key for key in units if key != target],
                      reason="다른 조항은 이동할 때 ID를 유지하는 조건을 직접 규정하지 않는다.")], issues=[])


async def main():
    parser = argparse.ArgumentParser()
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--omit-condition", action="store_true", help="두 번째 모의 응답에서 조건을 누락")
    modes.add_argument("--live", action="store_true", help="지정한 vLLM 서버에 예시와 원자료 전송")
    args = parser.parse_args()
    kb = Knowledge("review")
    if args.live:
        async with VLLMClient.from_env() as a, VLLMClient.from_env() as b:
            result = await read_claims(kb, REQUEST, extractor=a, reviewer=b, policy="selective")
    else:
        first = example_answer(kb.call("claim_material", REQUEST))
        first["application"] = []
        second = deepcopy(first)
        second["checks"] = [dict(unit="D1", source_unit=first["claims"][0]["proof"][0]["source_unit"],
                                 scenario="파일 이동 후에도 의미가 같은 경우",
                                 result="두 문장에서 모두 기존 ID를 유지한다.", outcome="agree")]
        if args.omit_condition:
            second["claims"][0]["proof"].pop()
            second["claims"][0]["scope"] = "모든 파일 이동"
        result = await read_claims(kb, REQUEST, extractor=ScriptedModel(json.dumps(first)),
                                   reviewer=ScriptedModel(json.dumps(second)), policy="selective")
    print(json.dumps(dict(mode="vllm" if args.live else "offline", **result), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
