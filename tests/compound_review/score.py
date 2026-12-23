"""Replay first submissions and expose the independent condition checks."""
import argparse
import asyncio
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
common = runpy.run_path(str(HERE.parent / "semantic_review/score.py"))


def rows():
    return [json.loads(line) for line in (HERE / "cases.jsonl").read_text().splitlines()]


async def verify_baseline(path):
    adapter = common["fixture"](path)
    import claim_review
    if Path(claim_review.__file__).resolve().parent != path:
        raise ValueError("unexpected checkout")
    for row in rows():
        if await common["replay"](row, adapter) != row["baseline"]:
            raise ValueError("baseline discrepancy " + row["id"])
    print("Baseline verified:", len(rows()))


async def evaluate():
    adapter = common["fixture"]()
    records = []
    for row in rows():
        r = await adapter(row).assess("always")
        if (r["material"]["fingerprint"] != row["fingerprint"] or
                r["route"]["roles_run"] != ["extract", "verify"] or r["readings"] != row["readings"]):
            raise ValueError("changed inputs or routing for " + row["id"])
        current = dict(status=r["status"], problems=sorted({p["code"] for p in r["problems"]}))
        records.append(dict(id=row["id"], stage=row["stage"], style=row["style"],
                            expected="needs_review" if row["defect"] else "candidate",
                            claims=[len(row["readings"][k]["claims"]) for k in ("extract", "verify")],
                            baseline=row["baseline"], live=row["live"], current=current,
                            diagnostic=[p for p in r["problems"] if p["code"] == "unproven_rule"],
                            matches=[note for note in r["wording"] if note.get("reason") == "compound_cases"]))
    summary = {}
    for subset in ("development", "holdout", "all", "분할", "일반"):
        block = [r for r in records if subset in ("all", r["stage"], r["style"])]
        summary[subset] = {name: common["summarize"](block, name) for name in ("baseline", "current")}
    return dict(summary=summary, cases=records)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--verify-baseline", type=Path, metavar="CHECKOUT")
    options = parser.parse_args()
    if options.verify_baseline:
        asyncio.run(verify_baseline(options.verify_baseline.resolve()))
    else:
        print(json.dumps(asyncio.run(evaluate()), ensure_ascii=False, indent=2))
