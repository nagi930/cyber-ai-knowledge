"""Regression checks for provenance, retrieval and non-writing changes."""
from copy import deepcopy
import json
import subprocess
import sys
import unittest

from build import collect
from knowledge import Knowledge, ROOT


class Evidence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = collect(ROOT)

    def setUp(self):
        self.data = deepcopy(self.baseline)
        self.source = self.data["sources"]["SRC-RECORD"]
        self.doc = self.data["nodes"]["KM-ID"]
        self.claim = self.doc["claims"][0]
        self.quote = "이 범위에서 문서번호는 id와 같은 뜻이다."
        self.source["content"] += "\n" + self.quote
        self.alias = dict(value="문서번호", source_id="SRC-RECORD", quote=self.quote)
        self.other = dict(self.claim, value="문서번호")

    def work(self):
        return Knowledge("revise", catalog=self.data)

    def compare(self, **changes):
        return self.work().call("compare_claims", {"claims": [dict(self.other, **changes)]})["findings"][0]

    def test_source_only_match_and_reverse_lookup(self):
        kb = self.work()
        result = kb.search(query="문서번호")
        self.assertEqual(result["results"], [])
        self.assertEqual(result["source_hits"][0]["id"], "SRC-RECORD")
        self.assertIn("KM-ID", result["source_hits"][0]["cited_by"])
        self.assertEqual(kb.prefetch(query="문서번호")["source_hits"], result["source_hits"])
        self.assertNotIn("source_hits", kb.search(query="문서번호", level="L1"))
        self.assertTrue(kb.search(query="별도색인누락")["next"])

    def test_display_alias_is_not_a_definition(self):
        self.doc["aliases"].append("문서번호")
        self.assertEqual(self.work().search(query="문서번호")["results"][0]["id"], "KM-ID")
        hit = self.compare()
        self.assertEqual(hit["action"], "check_value")
        self.assertEqual(hit["matches"][0]["differences"], ["value"])
        self.assertIsNone(hit["matches"][0]["alias_evidence"])

    def test_alias_only_in_its_claim_and_source(self):
        self.claim["value_aliases"] = [self.alias]
        self.assertEqual(self.compare()["action"], "reuse_candidate")
        self.assertEqual(self.compare()["matches"][0]["alias_evidence"], self.alias)
        self.assertEqual(self.compare(scope="다른 범위")["action"], "check_scope")
        for ids in ([], ["SRC-WORK"], ["UNKNOWN"]):
            self.assertEqual(self.compare(source_ids=ids)["action"], "check_source")
        self.doc["status"] = "draft"
        self.assertFalse(self.work().start()["readiness"]["ready"])

    def test_reject_invalid_alias_evidence(self):
        for invalid in (dict(quote="원문에 없는 문서번호와 id"), dict(source_id="SRC-WORK"),
                        dict(quote="문서번호"), dict(value="선택")):
            self.claim["value_aliases"] = [dict(self.alias, **invalid)]
            with self.assertRaisesRegex(ValueError, "alias"):
                self.work()
        self.claim["value_aliases"] = [self.alias]
        self.source["evidence_kind"] = "summary"
        with self.assertRaisesRegex(ValueError, "alias"):
            self.work()

    def test_location_does_not_supply_evidence(self):
        self.source.update(evidence_kind="locator", locator="본문 위치")
        self.assertIn("SRC-RECORD", self.work().assess_task()["blocked"])
        self.assertFalse(self.work().start()["tools"])
        del self.source["locator"]
        with self.assertRaisesRegex(ValueError, "locator"):
            self.work()
        self.source["evidence_kind"] = "incorrect"
        with self.assertRaisesRegex(ValueError, "evidence_kind"):
            self.work()

    def test_candidate_draft_is_not_absence(self):
        self.data["nodes"]["KM-MATCH"]["status"] = "draft"
        kb = Knowledge("design", catalog=self.data)
        self.assertTrue(kb.start()["readiness"]["ready"])
        result = kb.call("assess_task", {"decisions": ["match-claim", "unknown-decision"]})
        self.assertFalse(result["ready"])
        self.assertEqual(result["absent_decisions"], ["unknown-decision"])
        self.assertEqual(result["unbound_candidates"]["match-claim"], [{"id":"KM-MATCH", "status":"draft"}])
        self.assertEqual(result["criteria"], {})
        self.assertEqual(result["execution_authority"], "not_checked")
        self.assertEqual(result["case_inputs"], "not_checked")

    def test_worker_returns_separate_impacts_and_originals(self):
        kb = Knowledge("revise")
        args = dict(id="KM-OVERLAP", impact_id="KM-CLAIM", source_ids=["SRC-RECORD", "NOT-HERE"])
        packet = kb.prefetch(**args)
        self.assertEqual(packet["impact"], kb.impact("KM-OVERLAP"))
        self.assertEqual(packet["related_impact"], kb.impact("KM-CLAIM"))
        self.assertEqual(packet["missing_sources"], ["NOT-HERE"])
        self.assertEqual(packet["requested_sources"], [kb.source("SRC-RECORD")])
        self.assertEqual(packet["tools"], [])
        command = [sys.executable, "-B", str(ROOT/kb.start()["runner"]), "prefetch", json.dumps(args)]
        self.assertEqual(json.loads(subprocess.check_output(command)), packet)
        with self.assertRaises(ValueError):
            kb.prefetch(impact_id="NOT-HERE")

    def preview(self, transform, expected=None):
        kb = Knowledge("revise")
        path = ROOT / self.doc["path"]
        original = path.read_text()
        draft = original.replace("status: reviewed", "status: draft").replace(self.doc["version"], "1.0.1")
        change = dict(path=self.doc["path"], markdown=transform(draft),
                      expected_version=expected or self.doc["version"])
        try:
            return kb.call("preview_change", dict(reason="일치 여부 대조", changes=[change]))
        finally:
            self.assertEqual(path.read_text(), original)

    def test_unrelated_source_cannot_validate_meaning(self):
        result = self.preview(lambda s: s.replace("value: id", "value: 새로추정한내용"))
        self.assertFalse(result["written"])
        self.assertEqual((result["structure"], result["meaning"]), ("passed", "unverified"))
        entry = result["evidence"]["KM-ID"]
        self.assertTrue(entry["claims"][0]["changed"])
        self.assertFalse(entry["claims"][0]["literal_hits"])
        self.assertEqual(entry["removed_claims"], [self.claim])
        unchanged = self.preview(lambda s: s+"\n본문에서만 추가한 근거 없는 문장.\n")
        self.assertTrue(unchanged["evidence"]["KM-ID"]["body_changed"])
        self.assertEqual(unchanged["meaning"], "unverified")

    def test_actionable_draft_errors(self):
        for old, new, message in [
            ("SRC-RECORD", "ABSENT-REF", "ABSENT-REF"), ("status: draft", "status: reviewed", "status: draft"),
            ("1.0.1", "0.0.1", "increase draft"), ("level: L1", "level: L2", "level and topic")]:
            with self.subTest(message=message), self.assertRaisesRegex(ValueError, message):
                self.preview(lambda s: s.replace(old, new))
        with self.assertRaisesRegex(ValueError, "stale expected_version"):
            self.preview(lambda s: s, "0.0.1")

    def test_benchmark_does_not_enter_live_search(self):
        kb = Knowledge()
        for text in ("필수 이수 근거", "IN-07E", "MFG-RULE", "EDU-MAIN"):
            self.assertFalse(kb.search(query=text)["results"])
            self.assertFalse(kb.search(query=text)["source_hits"])
