"""Regression checks independent of the historical model's wording."""
from copy import deepcopy
import json
import subprocess
import sys
import unittest

from knowledge import Knowledge, ROOT
from verify_references import verify

HERE = ROOT/"tests"/"transfer"


def run_check(script):
    return subprocess.check_output([sys.executable, "-B", "-c", script], cwd=HERE, encoding="utf-8")


class ReferenceMigration(unittest.TestCase):
    def test_readonly_target_keeps_scope(self):
        data = json.loads(run_check("from worker import probe; import json; print(json.dumps(probe()))"))
        self.assertEqual(len(data), 6)
        for row in data:
            expected = "needs_review" if row["step"]=="draft" else "context_found"
            self.assertEqual(row["result"], expected)
        kb = Knowledge("revise")
        packet = kb.prefetch(id="KM-CLAIM")
        self.assertEqual(packet["impact"], kb.impact("KM-CLAIM"))
        self.assertEqual(packet["target"], kb.trace("KM-CLAIM"))

    def test_expected_links_and_paths(self):
        spec = json.loads((HERE/"management.json").read_text("utf-8"))
        self.assertEqual(verify(ROOT,spec), {"links":1, "routes":1, "claims":0})
        for f in ("source","path","typo","link"):
            changed = deepcopy(spec)
            if f=="source":
                changed["routes"][0]["sources"].remove("SRC-WORK")
            elif f=="path":
                changed["routes"][0]["chain"].remove("KM-IDENTITY")
            elif f=="link":
                changed["links"][0]["to"] = ["KM-ID"]
            else:
                changed["unrecognized"] = []
            with self.subTest(f=f), self.assertRaises(ValueError):
                verify(ROOT,changed)

    def test_recorded_file_changes(self):
        # Repeat disk and L4 checks against both AI-generated proposals per operation.
        result = run_check("""
from trial import *
for row in rows("responses.jsonl"):
    if row["changes"]:
        with workspace() as root:
            print(row["id"],len(exercise(root,row["case"],row["changes"])["paths"]))
""")
        self.assertEqual(result.splitlines(), ["01 4","03 4","04 1","08 1"])

    def test_injected_changes_rejected_at_expected_stage(self):
        controls = json.loads(run_check("from trial import *; print(json.dumps(controls()))"))
        self.assertEqual(len(controls), 8)
        self.assertEqual(controls,json.loads((HERE/"checks.json").read_text("utf-8"))["controls"])

    def test_responses_and_sample_match(self):
        result = run_check("from report import render; import json; print(json.dumps(render()))")
        summary, answers = json.loads(result)
        self.assertEqual(summary,json.loads((HERE/"summary.json").read_text("utf-8")))
        self.assertEqual(answers,(HERE/"answers.md").read_text("utf-8"))
        for row in map(json.loads,(HERE/"responses.jsonl").read_text("utf-8").splitlines()):
            if row["mode"]=="direct":
                for change in row["changes"]:
                    p = HERE/"sample"/"draft"/change["path"]
                    self.assertEqual(p.read_text("utf-8"), change["markdown"])
        self.assertNotIn("CK-TICKET",Knowledge().reserved_ids)
