"""Create the browsable appendix from the frozen inputs and graded outputs."""
from pathlib import Path
import sys
from score import HERE, CASES, RUBRIC, read

TITLES = {"01A":"같은 문구의 재등록", "01B":"같은 뜻의 다른 표기", "04A":"이미 반영된 정정",
          "04B":"완료 조건 추가", "07SA":"적용 과정 일치", "07SB":"적용 과정 확대",
          "07OA":"보존 대상 일치", "07OB":"보존 대상 확대", "07EA":"조문 본문 제공",
          "07EB":"조문 위치만 제공", "11A":"검토가 끝난 기준", "11B":"검토 중인 초안"}


def render():
    lines = ["---", "id: EVAL-015-ANSWERS", "type: evaluation", "status: reviewed", "version: 2.0.0",
             "updated: '2026-12-23'", "---", "", "# 문항별 답변과 두 채점자의 평가", "",
             "[결과 비교](README.md) / [채점 기준](criteria.md)", "",
             "문항에서 바꾼 조건을 먼저 확인하고 조회 방식별 응답을 펼쳐 읽는다. "
             "답변은 합성 자료를 사용한 당시 출력이다. 호출 수는 모델이 요청한 도구만 센다. "
             "실행마다 근거로 받은 자료가 다를 수 있다.", "",
             "| 문항 | 바꾼 조건 | 기대한 판단 | 직접 조회 호출 수 |",
             "| --- | --- | --- | --- |"]
    rows = read("responses.jsonl")
    for k, title in TITLES.items():
        counts = [str(r["calls"]) for r in rows if r["case"] == k and r["mode"] == "direct"]
        label = "회 → ".join(counts) + "회" if len(counts)>1 else "신규 " + counts[0] + "회"
        anchor = (k + " " + title).lower().replace(" ", "-")
        lines.append(f"| [{k}](#{anchor}) | {title} | {RUBRIC[k]['expected']} | {label} |")
    for k, title in TITLES.items():
        item = CASES[k]
        lines.extend(["", f"## {k} {title}", "", "> " + item["request"], ""])
        if "document" in item:
            doc = item["document"]
            text = doc["text"] or "조문 위치만 기록돼 있다."
            lines.extend([f'**{doc["id"]} {doc["locator"]}**  {text}', ""])
        if item["task"] == "design":
            lines.extend(["**MFG-RULE 검토 상태**  `" + item["rule_status"] + "`", ""])
        lines.extend(["**판정 기준**  " + RUBRIC[k]["required"], ""])
        for r in sorted((r for r in rows if r["case"] == k), key=lambda r:r["version"], reverse=True):
            how = "직접 조회" if r["mode"]=="direct" else "사전 조회"
            lines.extend(["<details>", f'<summary>{r["version"]} / {how} / {r["key"]} / '
                          f'{r["x"]["decision"]} / 호출 {r["calls"]}회 / 오류 {r["errors"]}회</summary>', "",
                          r["answer"], "", "**평가자 X**  " + r["x"]["reason"], "",
                          "**평가자 Y**  " + r["y"]["reason"], ""])
            if "adjudication" in r:
                lines.extend(["**기록 대조 후 판정**  " + r["adjudication"]["reason"], ""])
            lines.extend(["</details>", ""])
    return "\n".join(lines).rstrip()+"\n"


if __name__ == "__main__":
    path = HERE / "answers.md"
    data = render()
    if "--check" in sys.argv:
        if path.read_text(encoding="utf-8") != data:
            sys.exit("응답 부록을 다시 생성하세요.")
    else:
        path.write_text(data, encoding="utf-8")
