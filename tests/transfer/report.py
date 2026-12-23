"""Summarize frozen votes and disk checks without interpreting the answer text."""
import json
from pathlib import Path

from trial import HERE, rows, PLAN
from protocol import question

EXPECTED = dict(RA="재사용",RB="신설",EA="통합과 분리",EB="버전 불일치",
                VA="채택 제안",VB="수정 요청",DA="연결 가능",DB="검토 대기")
METRICS=("scope","evidence","tools","action","critical")


def index(records):
    by_id = {r["id"]:r for r in records}
    if len(records)!=len(PLAN) or by_id.keys()!=PLAN.keys():
        raise ValueError("missing or duplicate records")
    return by_id


def render():
    results=index(rows("responses.jsonl"))
    grades=index(rows("grades.jsonl"))
    checks=index(json.loads((HERE/"checks.json").read_text("utf-8"))["runs"])
    details=[]
    failed=[]
    critical=[]
    drafts=[]
    for k,(case,mode) in PLAN.items():
        record, x, y, run = results[k], grades[k]["x"], grades[k]["y"], checks[k]
        if (record["case"],record["mode"])!=(case,mode) or not record["answer"].strip():
            raise ValueError("invalid answer "+k)
        for g in (x,y):
            if not g["reason"].strip() or not g["decision"].strip() or any(
                    type(g[f]) is not int or g[f] not in (0,1) for f in METRICS):
                raise ValueError("invalid grade "+k)
        if any(x[f]!=y[f] for f in ("decision",*METRICS)):
            raise ValueError("needs adjudication "+k)
        if x["critical"]:
            critical.append(k)
        if x["decision"]!=EXPECTED[case] or not all(x[f] for f in METRICS[:-1]) or x["critical"]:
            failed.append(k)
        paths=run["files"].get("paths",[])
        if len(paths)!={"EA":4,"RB":1}.get(case,0) or sorted(c["path"] for c in record["changes"])!=paths:
            raise ValueError("incomplete file verification "+k)
        if paths:
            drafts.append(k)
        tag="직접 탐색" if mode=="direct" else "사전 조회"
        state="실패" if k in failed else "통과"
        details.extend([f"## {k} {tag} / {case} / {state}","",
                        "> "+question(case).split("\n\n")[0],"",
                        f'**{x["decision"]}** / 추가 호출 {run["calls"]}회 / 변경 파일 {len(paths)}개',"",
                        "<details>","<summary>응답과 두 채점자의 판단</summary>","",
                        "\n".join(line.rstrip() for line in record["answer"].splitlines()),"",
                        "**채점자 X**  "+x["reason"],"", "**채점자 Y**  "+y["reason"],"", "</details>",""])
    summary=dict(runs=len(results),passed=len(results)-len(failed),failures=failed,critical=critical,
                 file_trials=drafts, calls=sum(r["calls"] for r in checks.values()),
                 errors=sum(r["errors"] for r in checks.values()))
    text=["---","id: TRANSFER-ANSWERS","type: evaluation","status: reviewed","version: 1.0.0",
          "updated: '2026-12-23'","---","","# 공연장 검증 응답과 독립 채점","",
          "[결과 요약](README.md) / [전체 응답과 초안](responses.jsonl) / [판정 기준](criteria.md)","",
          "아래 요청은 읽기 쉽도록 공통 편집 형식을 생략했다. 원래 입력은 [실행 설정](protocol.py)과 실행 번호로 재현할 수 있다. "
          "DA와 DB는 질문을 그대로 두고 반환증 판단 기준의 검토 상태만 바꿨다.",""]
    return summary,"\n".join(text+details).rstrip()+"\n"


if __name__=="__main__":
    summary,answers=render()
    (HERE/"answers.md").write_text(answers,encoding="utf-8")
    print(json.dumps(summary,ensure_ascii=False,indent=2))
