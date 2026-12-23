"""Aggregate the independent semantic grades, never keyword-match a model answer."""
from collections import Counter
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
SCORES = ("scope", "evidence", "tool_use", "next_action", "critical")
MODES = ("direct", "prefetch")
REPS = (1, 2, 3)


def read(name):
    return list(map(json.loads, (HERE / name).read_text(encoding="utf-8").splitlines()))


def mapping(rows, key):
    result = {r[key]: r for r in rows}
    if len(rows) != len(result):
        raise ValueError("duplicate " + key)
    return result


CASES = mapping(read("inputs.jsonl"), "case")
PLAN = mapping(read("plan.jsonl"), "id")
RUBRIC = mapping(read("rubric.jsonl"), "case")


def verdict(row):
    a, b = row["x"], row["y"]
    for grade in (a, b):
        if (not grade["decision"].strip() or not grade["reason"].strip() or
                any(type(grade[f]) != int or grade[f] not in (0, 1) for f in SCORES)):
            raise ValueError("미채점 " + row["id"])
    different = {k for k in ("decision", *SCORES) if a[k] != b[k]}
    review = row.get("review", {})
    overrides = review.get("fields", {})
    if (set(overrides) != different or (different and not review.get("reason", "").strip()) or
            any(overrides[k] not in (a[k], b[k]) for k in different)):
        raise ValueError("채점 불일치 " + row["id"])
    return {**a, **overrides}


def summarize(rows):
    by_id = mapping(rows, "id")
    expected = {(c, m, n) for c in CASES for m in MODES for n in REPS}
    scheduled = {(r["case"], r["mode"], r["repeat"]) for r in PLAN.values()}
    if (by_id.keys() != PLAN.keys() or len(rows) != 144 or CASES.keys() != RUBRIC.keys()
            or len(CASES) != 24 or scheduled != expected):
        raise ValueError("누락되거나 잘못된 실행 목록")
    groups = Counter()
    grade, passed = {}, {}
    failures, critical, disputed = [], [], []
    for key, plan in PLAN.items():
        row = by_id[key]
        if any(row[k] != plan[k] for k in plan) or not row["answer"].strip():
            raise ValueError("응답 또는 실행 정보 오류 " + key)
        v = verdict(row)
        if row.get("review"):
            disputed.append(key)
        c, m, n = (plan[k] for k in ("case", "mode", "repeat"))
        idx = c, m, n
        task = CASES[c]["task"]
        grade[idx] = v["decision"]
        passed[idx] = (v["decision"] == RUBRIC[c]["expected"] and not v["critical"] and
                       all(v[k] for k in SCORES[:-1]))
        groups[task + "/" + m] += int(passed[idx])
        if not passed[idx]:
            failures.append(key)
        if v["critical"]:
            critical.append(key)
    weak = [c + "/" + m for c in CASES for m in MODES if sum(passed[c,m,n] for n in REPS) < 2]
    pairs = sum(passed[c,m,n] and passed[c[:-1]+"B",m,n]
                for c in CASES if c.endswith("A") for m in MODES for n in REPS)
    stable = sum(len({grade[c,m,n] for n in REPS}) == 1 for c in CASES for m in MODES)
    agree = sum(grade[c,"direct",n] == grade[c,"prefetch",n] for c in CASES for n in REPS)
    eligible = (not critical and not weak and len(groups) == 8 and min(groups.values()) >= 17
                and pairs >= 68 and stable >= 46 and agree >= 69)
    return dict(total=len(rows), passed=sum(passed.values()), by_task_mode=dict(sorted(groups.items())),
                both_passed=[pairs,72], stable=[stable,48], same_decision=[agree,72], weak=weak,
                failures=failures, critical=critical, adjudicated=disputed, eligible=eligible)


if __name__ == "__main__":
    print(json.dumps(summarize(read("results.jsonl")), indent=2, ensure_ascii=False))
