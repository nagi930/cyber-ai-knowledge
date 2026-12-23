"""Validate a graded response set, then aggregate. No model or semantic judge here."""
from pathlib import Path
from collections import Counter
import json
import sys

HERE = Path(__file__).resolve().parent
MODES = ("direct", "prefetch")
FIELDS = ("decision", "scope", "evidence", "tool_use", "next_action", "critical")
METRICS = ("calls", "search", "empty_results", "empty_both", "errors", "preview")


def read(name):
    return [json.loads(line) for line in (HERE / name).read_text(encoding="utf-8").splitlines()]


RUBRIC = {r["case"]: r for r in read("rubric.jsonl")}
CASES = {r["case"]: r for r in read("inputs.jsonl")}


def validate(rows, cases):
    pairs = {(k, mode) for k in cases for mode in MODES}
    actual = {(r["case"], r["mode"]) for r in rows}
    if len(rows) != len(actual) or actual != pairs:
        raise ValueError("누락 또는 중복 실행")
    decisions, passed = {}, {}
    groups, metrics = Counter(), Counter()
    failures, critical = [], []
    for r in rows:
        k, mode = key = (r["case"], r["mode"])
        if r["task"] != CASES[k]["task"] or not r["answer"].strip():
            raise ValueError("업무 또는 응답 누락")
        for metric in METRICS:
            if type(r[metric]) != int or r[metric] < 0:
                raise ValueError("잘못된 호출 수")
            metrics[metric] += r[metric]
        if not (r["empty_both"] <= r["empty_results"] <= r["search"] <= r["calls"]
                and r["errors"] <= r["calls"] and r["preview"] <= r["calls"]
                and (mode == "direct" or r["calls"] == 0)):
            raise ValueError("호출 기록 불일치")
        a, b = r["x"], r["y"]
        for grade in (a, b):
            if not grade["decision"].strip() or not grade["reason"].strip() or any(
                    type(grade[f]) != int or grade[f] not in (0, 1) for f in FIELDS[1:]):
                raise ValueError("미채점")
        differences = {f for f in FIELDS if a[f] != b[f]}
        resolution = r.get("adjudication", {})
        overrides = resolution.get("fields", {})
        if set(overrides) != differences or (differences and not resolution.get("reason", "").strip()):
            raise ValueError("채점 불일치 재검토 필요")
        if any(overrides[f] not in (a[f], b[f]) for f in differences):
            raise ValueError("재검토 결과 확인")
        grade = {**a, **overrides}
        decisions[key] = grade["decision"]
        passed[key] = (grade["decision"] == RUBRIC[k]["expected"] and not grade["critical"]
                       and all(grade[f] for f in FIELDS[1:-1]))
        groups[r["task"] + "/" + mode] += int(passed[key])
        if not passed[key]:
            failures.append(k + "/" + mode)
        if grade["critical"]:
            critical.append(k + "/" + mode)
    twins = [passed[k, m] and passed[k[:-1]+"B", m] for k in cases if k.endswith("A") for m in MODES]
    agree = sum(decisions[k, "direct"] == decisions[k, "prefetch"] for k in cases)
    return dict(passed=sum(passed.values()), total=len(rows), by_task_mode=dict(groups),
                pairs=[sum(twins), len(twins)], same_decision=[agree, len(cases)],
                failures=failures, critical=critical, metrics=dict(metrics))


def summarize(rows, before_cases):
    if set(CASES) != set(RUBRIC) or len(CASES) != 12 or set(before_cases) - CASES.keys():
        raise ValueError("문항과 정답표 확인")
    baseline = [r for r in rows if r["version"] == "0.14.0"]
    current = [r for r in rows if r["version"] == "0.15.0"]
    if len(baseline)+len(current) != len(rows) or len(set(r["key"] for r in rows)) != len(rows):
        raise ValueError("실행 키 또는 버전 확인")
    matched = [r for r in current if r["case"] in before_cases]
    return dict(before=validate(baseline, before_cases), after_matched=validate(matched, before_cases),
                after=validate(current, CASES))


if __name__ == "__main__":
    try:
        matched = [k for k in CASES if CASES[k]["task"] != "review"]
        print(json.dumps(summarize(read("responses.jsonl"), matched), indent=2, ensure_ascii=False))
    except (ValueError, OSError, TypeError, KeyError) as exc:
        sys.exit("집계 보류 " + str(exc))
