"""Replay the same two first submissions through the review gate, without a model."""
import argparse
import asyncio
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def rows():
    return [json.loads(line) for line in (HERE / "cases.jsonl").read_text().splitlines()]


def fixture(checkout=ROOT):
    # Reuse the original offline adapter, including its source numbering and titles.
    return runpy.run_path(str(checkout / "tests/review_policy/score.py"))["Case"]


async def replay(row, adapter):
    result = await adapter(row).assess("always")
    if (result["material"]["fingerprint"] != row["fingerprint"]
            or result["route"]["roles_run"] != ["extract", "verify"]):
        raise ValueError("changed inputs or routing for " + row["id"])
    return dict(status=result["status"], problems=sorted({p["code"] for p in result["problems"]}))


def summarize(records, version):
    normal = [r for r in records if r["expected"] == "candidate"]
    defects = [r for r in records if r["expected"] == "needs_review"]
    different = [r for r in normal if r["claims"][0] != r["claims"][1]]
    def held(group):
        return sum(r[version]["status"] == "needs_review" for r in group)
    return dict(total=len(records), correct=sum(r[version]["status"] == r["expected"] for r in records),
                valid=len(normal), false_holds=held(normal), defective=len(defects),
                unsafe_passes=len(defects)-held(defects), unequal_counts_valid=len(different),
                unequal_counts_resolved=len(different)-held(different),
                invalid_readings=sum("invalid_reading" in r[version]["problems"] for r in records))


async def evaluate():
    adapter = fixture()
    records = []
    for row in rows():
        records.append(dict(id=row["id"], stage=row["stage"], style=row["style"],
                            expected="needs_review" if row["defect"] else "candidate",
                            claims=[len(row["readings"][k]["claims"]) for k in ("extract","verify")],
                            baseline=row["baseline"], live=row["live"], current=await replay(row, adapter)))
    summary = {}
    for subset in ("development", "holdout", "all", "분할", "일반"):
        block = [r for r in records if subset in ("all", r["stage"], r["style"])]
        # The initial 12 and later 6 live runs use different versions.
        versions = ["baseline", "current"] if subset not in ("development", "holdout") else [
            "baseline", "live", "current"]
        summary[subset] = {name: summarize(block, name) for name in versions}
    return dict(summary=summary, cases=records)


async def verify_baseline(checkout):
    adapter = fixture(checkout)
    import claim_review
    if Path(claim_review.__file__).resolve().parent != checkout:
        raise ValueError("unexpected checkout")
    for row in rows():
        if await replay(row, adapter) != row["baseline"]:
            raise ValueError("baseline discrepancy " + row["id"])
    print("Baseline verified:", len(rows()))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--verify-baseline", type=Path, metavar="CHECKOUT")
    options = parser.parse_args()
    if options.verify_baseline:
        asyncio.run(verify_baseline(options.verify_baseline.resolve()))
    else:
        print(json.dumps(asyncio.run(evaluate()), ensure_ascii=False, indent=2))
