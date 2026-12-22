"""Counterexamples exercise the actual reader and reviewer with synthetic evidence."""
from copy import deepcopy
import importlib.util
import json
import subprocess
import sys
import unittest

from evidence import Incident
from knowledge import Knowledge, ROOT


@unittest.skipUnless(importlib.util.find_spec("yaml"), "install editor requirements")
class RSCReviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import replay
        cls.module = replay
        cls.kb = Knowledge("triage")
        cls.inputs = replay.cases(cls.kb)
        cls.refs = replay.references()

    def example(self, key, **changes):
        incident, _ = self.inputs[key]
        records = deepcopy(incident._records)
        for section, patch in changes.items():
            records[section].update(patch)
        return self.module.replay(self.kb, Incident(incident._event, records))

    def reject(self, key, code, *, result=None, report=None):
        with self.assertRaisesRegex(ValueError, code):
            self.module.check_reference(result or self.example(key), report or self.refs[key])

    def test_field_conflict_excludes_only_request(self):
        result = self.example("P1", request={"field": "body.displayName"})
        row = result["evidence"]["read_request_evidence"]
        self.assertEqual(row["conflicting_fields"], ["match_location", "field"])
        self.assertNotIn("data", row)
        self.assertEqual(result["evidence"]["read_asset_context"]["status"], "available")
        self.reject("P1", "match_location_mismatch", result=result)

    def test_identical_quote_at_same_offset_in_wrong_field(self):
        result = self.example("P2", request={"text": "selection=Kim&displayName=Publish"})
        self.reject("P2", "quote_field_mismatch", result=result)

    def test_not_a_parser_for_unknown_or_ambiguous_forms(self):
        for text in ("selection=Kim&selection=Publish", "selection=Pub%6Cish", "selection=Publish+"):
            start = text.index("=") + 1
            result = self.example("P2", request={"text": text, "quote": text[start:],
                                                 "span": [start, len(text)]})
            row = result["evidence"]["read_request_evidence"]
            self.assertEqual(row["status"], "unverified")
            self.assertNotIn("data", row)

    def test_different_registry_advisory_keeps_independent_evidence(self):
        result = self.example("H1", registry={"cve": "CVE-2021-44228"})
        self.assertEqual(result["evidence"]["lookup_rule_registry"]["status"], "conflict")
        self.assertNotIn("CVE-2021-44228", json.dumps(result["evidence"]))
        self.assertEqual(result["evidence"]["read_collection_history"]["next_lookup"],
                         "alternate_archive")
        self.reject("H1", "registry_cve_mismatch", result=result)

    def test_permission_or_exception_invalidates_submission_claim(self):
        self.reject("P2", "role_permits_submission",
                    result=self.example("P2", asset={"principal_role": "editor"}))
        for value in (True, None):
            self.reject("P2", "exception_not_excluded",
                        result=self.example("P2", asset={"exception": value}))

    def test_attempt_is_not_normal_use_or_proven_execution(self):
        ref = dict(self.refs["X1"], verdict="false_positive")
        self.reject("X1", "verdict_basis_mismatch", report=ref)
        self.reject("X1", "processing_scope_mismatch",
                    result=self.example("X1", processing={"target_outcome": "실행 확인"}))
        self.reject("X1", "impact_basis_mismatch", result=self.example("X1", asset={"rsc_support": False}))

    def test_conflicting_field_names_are_visible_without_values(self):
        event = self.inputs["P4"][0]._event
        revised = dict(event, request_id="unrelated")
        result = self.example("P4", request={"binding": revised})
        row = result["evidence"]["read_request_evidence"]
        self.assertEqual(row["conflicting_fields"], ["request_id"])
        self.assertNotIn("unrelated", json.dumps(row))
        self.reject("P4", "conflict_fields_mismatch", result=result)
        self.assertEqual(self.example("P4")["evidence"]["read_request_evidence"]["conflicting_fields"],
                         ["capture_id"])

    def test_swapped_answers_are_rejected_even_with_correct_paths(self):
        for name, other in (("P1", "P2"), ("P2", "P1"), ("X1", "X2"), ("X2", "X1")):
            with self.subTest(name=name):
                self.reject(name, "decision_basis_mismatch", report=self.refs[other])

    def test_action_only_and_unrelated_citations(self):
        for name in self.refs:
            with self.subTest(name=name):
                self.reject(name, "missing_claim_fields",
                            report=dict(self.refs[name], fields=["read_event.action"]))
        self.reject("X1", "missing_claim_sources",
                    report=dict(self.refs["X1"], paths=[["RSC-10", "RSC-8", "RSC-5", "REACT"]]))

    def test_discovery_uses_only_observed_public_clues(self):
        for key in ("P1", "H5", "X1"):
            incident, expected = self.inputs[key]
            event = incident.call("read_event", {})["data"]
            self.assertEqual(self.module.discover(self.kb, event), expected)
            self.assertEqual(self.kb.prefetch(**expected)["routes"][0]["root"], "RSC-10")
        raw = {"vendor": "Cloudflare", "request_excerpt": "React2Shell",
               "rule_ref": "private-ref", "alert_name": "unlisted"}
        keys = self.module.discover(self.kb, raw)
        self.assertEqual(keys, {"waf_vendor": "Cloudflare"})
        self.assertEqual(self.kb.prefetch(**keys)["retrieval"], "ambiguous")
        with self.assertRaisesRegex(ValueError, "no_public_clue"):
            self.module.replay(self.kb, Incident(raw, {}))

    def test_incompatible_title_and_cve_do_not_switch_topics(self):
        event = {"vendor": "Cloudflare", "alert_name": "React2Shell", "reported_cve": "CVE-2021-44228"}
        with self.assertRaisesRegex(ValueError, "public_clue_conflict"):
            self.module.discover(self.kb, event)
        packet = self.kb.prefetch(waf_vendor=event["vendor"], signature=event["alert_name"],
                                  cve=event["reported_cve"])
        self.assertEqual(packet["retrieval"], "unverified_mapping")
        self.assertEqual(packet["routes"], [])

    def test_discovery_cli_is_separate_from_evidence(self):
        result = json.loads(subprocess.check_output(
            [sys.executable, "replay.py", "H5", "--discover"], cwd=ROOT))
        self.assertEqual(result["entries"], ["RSC-10"])
        self.assertEqual(result["public_filters"], {"waf_vendor": "Cloudflare", "cve": "CVE-2025-55182"})
        self.assertNotIn("evidence", result)
        self.assertNotIn("editorial_reference", result)
