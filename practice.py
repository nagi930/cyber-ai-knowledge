"""Offline rehearsal. Add a synthetic notice only to a fresh in-memory catalog."""
from copy import deepcopy

from build import collect
from knowledge import DEFAULT, ROOT, Knowledge


def run():
    data = collect(ROOT)
    data["sources"]["DEMO-NOTICE"] = {
        "id": "DEMO-NOTICE", "domain": DEFAULT, "origin": "synthetic", "status": "reviewed",
        "type": "source", "path": DEFAULT + "/sources/가상 도서관 안내.md",
        "title": "가상 도서관 안내", "content": "일반 회원의 대출 기간은 14일이다."}
    claim = {"subject": "도서 대출", "property": "대출 기간", "scope": "일반 회원",
             "value": "14일", "source_ids": ["DEMO-NOTICE"]}
    data["nodes"]["DEMO-LOAN"] = {
        "id": "DEMO-LOAN", "domain": DEFAULT, "level": "L1", "topic": "practice",
        "origin": "synthetic", "type": "knowledge", "status": "reviewed", "version": "0.1.0",
        "path": DEFAULT + "/L1/practice/일반 회원의 대출 기간.md", "source_ids": ["DEMO-NOTICE"],
        "title": "일반 회원의 도서 대출 기간", "content": "일반 회원은 책을 14일 동안 빌릴 수 있다.",
        "claims": [deepcopy(claim)]}
    kb = Knowledge(catalog=data)
    # The caller supplies a structured reading of each sentence. No generation is simulated.
    claims = [claim, dict(claim, property="연장 횟수", value="1회", source_ids=[]),
              dict(claim, scope="교직원", value="30일", source_ids=[]),
              dict(claim, value="21일", source_ids=[])]
    packet = kb.prefetch(query="도서 대출", claims=claims)
    return packet, kb.assess_task(decisions=["match-claim", "allow-renewal"])


if __name__ == "__main__":
    packet, gap = run()
    print("가상 도서관 자료를 한 주장씩 비교합니다. 원본은 바뀌지 않습니다.\n")
    labels = {"reuse_candidate": "기존 주장을 다시 쓸 수 있습니다. 적용 시점을 대조하세요.",
              "inspect_candidates": "같은 대상의 다른 속성입니다. 원문과 기존 글의 범위를 확인하세요.",
              "check_scope": "적용 대상이 다릅니다. 두 조건을 따로 보존하세요.",
              "conflict": "같은 조건에서 값이 다릅니다. 적용일을 확인하기 전에는 결론을 보류하세요."}
    for i, item in enumerate(packet["comparison"]["findings"], 1):
        c = item["claim"]
        print(f"{i}. {c['scope']} / {c['property']} / {c['value']}")
        print("  ", labels.get(item["action"], item["action"]))
    print("\n이미 있는 판단 기준", gap["criteria"]["match-claim"])
    print("별도 규정이 필요한 결정", ", ".join(gap["missing_decisions"]))
