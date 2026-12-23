"""Per-case tool frequency. A repeated request may serve a legitimate purpose."""
from collections import Counter, defaultdict
import json
from statistics import median
from score import CASES, PLAN, read


def summarize(calls):
    groups = defaultdict(list)
    for r in calls:
        task = PLAN[r["id"]]
        if task["mode"] == "direct":
            groups[task["case"][:2]].append(r)
    data = {}
    for num in sorted(groups):
        rows = groups[num]
        counts = Counter()
        repeats = Counter()
        per_run = []
        for row in rows:
            history = set()
            per_run.append(len(row["requests"]))
            for req in row["requests"]:
                key = json.dumps(req, sort_keys=True, ensure_ascii=False)
                if key in history:
                    repeats[req["name"]] += 1
                history.add(key)
                counts[req["name"]] += 1
        data[num] = dict(task=CASES[num+"A"]["task"], runs=len(rows), total=sum(per_run),
                         minimum=min(per_run), maximum=max(per_run), median=median(per_run),
                         errors=sum(len(r["errors"]) for r in rows), repeated=dict(repeats),
                         tools=dict(counts.most_common()))
    return data


if __name__ == "__main__":
    print(json.dumps(summarize(read("calls.jsonl")), ensure_ascii=False, indent=2))
