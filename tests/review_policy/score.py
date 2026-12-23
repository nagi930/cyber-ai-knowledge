"""Offline scoring only. Never call a provider or alter the active knowledge domain."""
import asyncio
from copy import deepcopy
import json
from pathlib import Path
from statistics import median
import sys
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from claim_review import analyze, material, validate_pass, missing_limits
from review_prompts import EXTRACT


class Case:
    """Only supply frozen source bodies for this one text. Exclude retrieval from scoring."""
    domain = "knowledge-management"

    def __init__(self, row):
        self.row = row
        self.sources = {}
        for n, text in enumerate(row['sources'], 1):
            sid = f"SRC-P{row['id']}-{n}"
            self.sources[sid] = dict(id=sid, title="자료 "+sid[5:], version="1.0.0",
                                     evidence_kind="original", status="reviewed", content=text)
        self.args = dict(text=row["document"],source_ids=list(self.sources))

    def source(self, key):
        return self.sources[key]

    def call(self, name, args):
        if name == "compare_claims":
            return {"review_required":True}
        assert name == "claim_material"
        with patch("claim_review.bind", return_value=None):
            return material(self, **args)

    def reader(self, role):
        async def answer(prompt, packet, spec):
            return deepcopy(self.row["readings"][role])
        return answer

    async def assess(self, policy):
        result = await analyze(self, self.args, self.reader("extract"), self.reader("verify"), policy=policy)
        if any(p["code"] in ("reader_failed", "stale_material") for p in result["problems"]):
            raise ValueError("unusable recorded response " + self.row["id"])
        return result

    def single(self):
        raw = self.row["readings"]["extract"]
        packet = self.call("claim_material",self.args)
        facts = validate_pass(packet,"extract",raw,EXTRACT)
        hold = bool(not facts or raw["issues"] or list(missing_limits(packet,facts)))
        return dict(roles=["extract"],invalid=[],fidelity="needs_review" if hold else "consistent",
                    status="needs_review" if hold else "candidate",
                    application="needs_input" if raw["application"] else "not_assessed" if hold else "no_gap_reported")


def compact(r):
    return dict(roles=r["route"]["roles_run"],
                invalid=[p["role"] for p in r.get("problems",[]) if p["code"]=="invalid_reading"], **{k:r[k] for k in ("status","fidelity")},
                application=r["application"]["status"] if isinstance(r["application"],dict) else r["application"])


def score(row, result):
    defect = bool(row["defect"])
    gap = row["gap"]
    app = result["application"]
    roles = result["roles"]
    needed = [g["needed"] for role in roles for g in row["readings"][role]["application"]]
    terms = {"전환 연도": ("연도",), "승인자 명단": ("승인","명단")}
    correct_gap = None if defect else (
        app == "needs_input" and any(all(t in text for t in terms[gap]) for text in needed)
        if gap else app == "no_gap_reported")
    same = result["fidelity"] == "consistent"
    structured = result["status"] == "candidate"
    ready = structured and app == "no_gap_reported"
    costs = [row["measure"][role] for role in roles]
    return dict(id=row["id"], fidelity_ok=same != defect, application_ok=correct_gap,
                combined_ok=ready == (not defect and not gap), false_hold=not defect and not structured,
                unsafe_pass=defect and structured, calls=len(roles),
                chars=sum(m["request_chars"]+m["response_chars"] for m in costs),
                seconds=round(sum(m["model_seconds"] for m in costs),4), **result)


def summarize(rows):
    out = {key:sum(item[key] or 0 for item in rows) for key in
           ("fidelity_ok","application_ok","combined_ok","false_hold","unsafe_pass","calls","chars")}
    out["invalid_readings"] = sum(len(r["invalid"]) for r in rows)
    out["median_seconds"] = round(median(r["seconds"] for r in rows),2)
    return out


async def evaluate():
    rows = [json.loads(line) for line in (HERE/"cases.jsonl").read_text().splitlines()]
    assert len(rows)==len({r["id"] for r in rows})==12
    results = {mode:[] for mode in ("single","always","selective_live","selective_replay")}
    for row in rows:
        kb=Case(row)
        pair=await kb.assess("always")
        chosen=await kb.assess("selective")
        # Archive the actual run. The later text-copy check must not be credited to it.
        initial=compact(row["live"])
        if "verify" in initial["roles"]:
            assert initial["roles"] == ["extract","verify"]
            assert row["live"]["route"]["decision"] == "independent"
        else:
            assert initial == kb.single()
        for mode,value in (("single",kb.single()), ("always",compact(pair)),
                           ("selective_live",initial), ("selective_replay",compact(chosen))):
            results[mode].append(score(row,value))
    return dict(summary={mode:summarize(values) for mode,values in results.items()}, cases=results)


if __name__ == "__main__":
    print(json.dumps(asyncio.run(evaluate()),ensure_ascii=False,indent=2))
