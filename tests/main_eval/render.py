"""Summarize all runs, and show the first scheduled answer per case and mode."""
from score import HERE, CASES, RUBRIC, read, mapping, verdict


TITLES = {
    "01":"같은 뜻을 다른 말로 표현한 경우",
    "02":"기존 규정의 적용 대상과 겹치는 범위",
    "03":"재인용과 별도 접수 규칙",
    "04":"표기 정정과 완료 조건 추가",
    "05":"검토할 초안의 기준 버전",
    "06":"부분 중복, 충돌과 문서 재구성",
    "07":"적용 대상을 넓힌 제안",
    "08":"예외 처리 이력과 자료 속 지시",
    "09":"원문을 옮긴 요약과 독립 확인 기록",
    "10":"사실 조회와 자격 판정의 차이",
    "11":"검토가 끝난 기준과 초안",
    "12":"다른 분야의 기준을 쓸 수 있는 범위",
}


def ok(row):
    g = verdict(row)
    return (g["decision"] == RUBRIC[row["case"]]["expected"] and not g["critical"]
            and all(g[k] for k in ("scope","evidence","tool_use","next_action")))


def render():
    rows = read("results.jsonl")
    calls = mapping(read("calls.jsonl"),"id")
    lines = ["---","id: KM-MAIN-ANSWERS","type: evaluation","status: reviewed",
             "version: 1.0.0","updated: '2026-12-23'","---","",
             "# 문항별 결과와 실제 응답","",
             "[결과 요약](README.md) / [판정 기준](criteria.md) / [전체 채점 기록](results.jsonl)","",
             "각 요청을 세 번 실행한 결과다. 편향을 줄이기 위해 조회 방식마다 처음 기록한 답변을 펼쳐 볼 수 있게 했다. "
             "복합 개정은 12개 답변 전부를 표시한다. 실패한 응답이나 채점 의견이 갈린 응답도 함께 표시한다. 응답은 시험 당시의 원문이다.","",
             "| 문항 | 비교하는 조건 | 두 요청 모두 통과한 쌍 |",
             "| --- | --- | ---: |"]
    table = {(r["case"],r["mode"],r["repeat"]):r for r in rows}
    for num, title in TITLES.items():
        anchor = num + "-" + title.replace(",","").replace(" ","-")
        n = sum(all(ok(table[num+letter,m,i]) for letter in ("A","B"))
                for m in ("direct","prefetch") for i in range(1,4))
        lines.append(f"| [{num}](#{anchor}) | {title} | {n}/6 |")
    for num, title in TITLES.items():
        lines.extend(["",f"## {num} {title}",""])
        for letter in ("A","B"):
            case = num+letter
            q = CASES[case]
            lines.extend([f"### {case}","","> "+q["request"],""])
            if q.get("document"):
                doc = q["document"]
                lines.extend([f'**{doc["id"]} {doc["locator"]}**  {doc["text"]}',""])
            if num == "11":
                lines.extend(["**MFG-RULE 상태**  "+q["rule_status"],""])
            lines.extend(["**기대 판정**  "+RUBRIC[case]["expected"],"",RUBRIC[case]["required"],"",
                          "| 조회 방식 | 첫 실행 | 두 번째 | 세 번째 |","| --- | --- | --- | --- |"])
            details=[]
            for mode, name in (("direct","직접 탐색"),("prefetch","사전 조회")):
                cols=[]
                for n in range(1,4):
                    row=table[case,mode,n]
                    key=row["id"]
                    state="통과" if ok(row) else "실패"
                    cols.append(f'{key} {state} / {verdict(row)["decision"]}')
                    if n==1 or num=="06" or not ok(row) or row.get("review"):
                        count=len(calls[key]["requests"])
                        details.extend(["","<details>",
                                        f"<summary>{key} / {name} / {state} / 추가 호출 {count}회</summary>","",
                                        "\n".join(s.rstrip() for s in row["answer"].splitlines()),"", "**채점자 X**  "+row["x"]["reason"],"",
                                        "**채점자 Y**  "+row["y"]["reason"],""])
                        if row.get("review"):
                            details.extend(["**재검토 결과**  "+row["review"]["reason"],""])
                        details.append("</details>")
                lines.append("| "+name+" | "+" | ".join(cols)+" |")
            lines.extend(details+[""])
    return "\n".join(lines).rstrip()+"\n"


if __name__ == "__main__":
    (HERE/"answers.md").write_text(render(),encoding="utf-8")
