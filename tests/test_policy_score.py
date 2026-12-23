"""Keep the original run, current replay and source-only check distinguishable."""
import asyncio
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import unittest

BASE=Path(__file__).parent/"review_policy"
spec=spec_from_file_location("policy_score",BASE/"score.py")
scoring=module_from_spec(spec)
spec.loader.exec_module(scoring)


class ScoreTest(unittest.TestCase):
    def test_fixture_counts_and_reproducibility(self):
        report=asyncio.run(scoring.evaluate())
        self.assertEqual(report,json.loads((BASE/"results.json").read_text()))
        self.assertEqual(report["summary"]["selective_live"]["calls"],17)
        for mode in report["cases"].values():
            self.assertEqual(len(mode),12)
            self.assertEqual(sum(r["application_ok"] is not None for r in mode),7)
            self.assertFalse(any(r["unsafe_pass"] for r in mode))

    def test_retested_reviewer_reports_errors_without_replacing_the_submitted_value(self):
        from claim_review import validate_pass
        from review_prompts import VERIFY
        retries = json.loads((BASE/"followup.json").read_text())
        self.assertEqual(set(retries), {"02", "05", "08"})
        for line in (BASE/"cases.jsonl").read_text().splitlines():
            row = json.loads(line)
            if row["id"] not in retries:
                continue
            kb = scoring.Case(row)
            packet = kb.call("claim_material", kb.args)
            with self.assertRaisesRegex(ValueError, "value outside statement"):
                validate_pass(packet, "verify", row["readings"]["verify"], VERIFY)
            raw = retries[row["id"]]
            validate_pass(packet, "verify", raw, VERIFY)
            self.assertTrue(raw["issues"])

    def test_literal_copy_cannot_override_disputed_interpretation(self):
        for line in (BASE/"cases.jsonl").read_text().splitlines():
            row=json.loads(line)
            if row["id"] not in ("03","06","09"):
                continue
            result=asyncio.run(scoring.Case(row).assess("selective"))
            self.assertTrue(result["literal_copy"])
            self.assertEqual(result["fidelity"],"consistent")
            self.assertEqual(result["interpretation"],"needs_review")
            self.assertEqual(result["status"],"needs_review")
            self.assertFalse(result["candidates"])
            self.assertNotIn("comparison",result)

    def test_subject_is_not_a_free_pass_for_limits(self):
        from review_policy import repeats_subject
        row=json.loads((BASE/"cases.jsonl").read_text().splitlines()[6])
        packet=scoring.Case(row).call("claim_material",scoring.Case(row).args)
        from claim_review import inspect_reading
        facts=inspect_reading(packet,{k:v for k,v in row['readings']['extract'].items() if k!='application'})
        self.assertTrue(repeats_subject(packet,facts))
        for suffix in ("만", " 전용", "에 한해", " 중 10명 이상"):
            packet["document"]["units"]["D1"]["text"]=row["document"]+suffix
            packet["sources"][0]["units"]["S1.1"]["text"]=row["document"]+suffix
            self.assertFalse(repeats_subject(packet,facts))
