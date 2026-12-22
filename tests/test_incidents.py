import importlib.util
import json
import subprocess
import sys
import unittest

from evidence import Incident, collection_step
from knowledge import Knowledge, ROOT


class IncidentTests(unittest.TestCase):
    def test_only_exact_public_topic_titles_can_fall_back(self):
        for task in ("triage", "evaluate", "select"):
            kb = Knowledge(task)
            p = kb.prefetch(waf_vendor="Cloudflare", signature=" react2shell ")
            self.assertEqual(p["rule_lookup"], {"status": "unmatched"})
            self.assertEqual(p["routes"], kb.prefetch(waf_vendor="Cloudflare", topic="RSC")["routes"])
            self.assertFalse(any(n.get("waf_vendor", "Cloudflare") != "Cloudflare"
                                 for n in p["routes"][0]["nodes"]))
            for name in ("React2Shell sample", "React2", "5fb92fba", "CWE-502"):
                self.assertEqual(kb.prefetch(waf_vendor="Cloudflare", signature=name)["retrieval"],
                                 "no_match")
            self.assertEqual(kb.prefetch(waf_vendor="OWASP CRS", signature="React2Shell")["retrieval"],
                             "no_match")

    def test_one_event_only(self):
        incident = Incident({"capture_id": "local", "answer": "ignored"}, {})
        self.assertEqual(len(incident.tools()), 6)
        for name in ("read_event", "read_request_evidence"):
            with self.assertRaises(ValueError):
                incident.call(name, {"request_id": "other"})
        with self.assertRaises(ValueError):
            incident.call("read_example_pair", {})
        incident.call("read_event", {})["data"].clear()
        self.assertEqual(incident.call("read_event", {})["data"], {"capture_id": "local"})
        self.assertEqual(incident.call("read_asset_context", {}), {"status": "not_provided"})

    def test_missing_join_is_not_equality(self):
        v = Incident({}, {"request": {"text": "unrelated", "binding": {}}})
        reply = v.call("read_request_evidence", {})
        self.assertEqual(reply["status"], "unverified")
        self.assertNotIn("data", reply)

    def test_collection_scope_and_clock(self):
        event = {"request_time": "2025-12-05T10:14:00+09:00"}
        data = {"collector_started_at": "2025-12-05T01:14:00Z", "field": "matched_value"}
        self.assertEqual(collection_step(event, data), "check_record")
        data["collector_started_at"] = "2025-12-05T01:15:00Z"
        self.assertEqual(collection_step(event, data), "confirm_backfill")
        data.update(backfill=True, scope_confirmed=True)
        self.assertEqual(collection_step(event, data), "check_record")
        data["backfill"] = False
        self.assertEqual(collection_step(event, data), "alternate_archive")
        self.assertEqual(collection_step(event, dict(data, field="other")), "confirm_scope")
        data["collector_started_at"] = "2025-12-05T11:00:00"
        self.assertEqual(collection_step(event, data), "confirm_scope")


@unittest.skipUnless(importlib.util.find_spec("yaml"), "install editor requirements")
class ReplayTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import replay
        cls.module = replay
        cls.kb = Knowledge("triage")
        cls.cases = replay.cases()

    def run_case(self, key):
        return self.module.replay(self.kb, *self.cases[key])

    def test_direct_and_prefetch_and_reference_chains(self):
        refs = self.module.references()
        self.assertEqual(set(self.cases), set(refs))
        self.assertEqual(len(refs), 13)
        for key in self.cases:
            with self.subTest(case=key):
                output = self.run_case(key)
                self.module.check_reference(output, refs[key])
                self.assertEqual(output["knowledge"]["tools"], [])
                self.assertNotIn("example", output["knowledge"])
                self.assertNotIn("reviews", json.dumps(output))
                self.assertNotIn("verdict", json.dumps(output["evidence"]))
                self.assertEqual(output["knowledge"]["system"], self.kb.start()["system"])
        self.assertEqual({r["verdict"] for r in refs.values()},
                         {"true_positive", "false_positive", "inconclusive"})

    def test_wrong_edge_or_excluded_observation_rejected(self):
        p = self.run_case("P4")
        ref = self.module.references()["P4"]
        with self.assertRaises(ValueError):
            self.module.check_reference(p, dict(ref, fields=["read_request_evidence.text"]))
        for path in (["RSC-10", "REACT"], ["RSC-10", "RSC-8", "RSC-2", "AWS-LOG"]):
            with self.assertRaises(ValueError):
                self.module.check_reference(p, dict(ref, paths=[path]))

    def test_variants_share_knowledge_but_not_evidence(self):
        for group in (("H1", "H2", "H3", "H4", "H5"), ("P1", "P2", "P3", "P4", "P5"),
                      ("X1", "X2", "X3")):
            base = self.run_case(group[0])
            for key in group[1:]:
                item = self.run_case(key)
                self.assertEqual(item["knowledge"], base["knowledge"])
                diffs = [k for k, v in item["evidence"].items() if v != base["evidence"][k]]
                self.assertEqual(len(diffs), 1)
        self.assertEqual(self.run_case("P1")["knowledge"]["rule_lookup"]["status"], "unmatched")
        self.assertEqual(self.run_case("X1")["knowledge"]["rule_lookup"]["status"], "matched")

    def test_conflicting_records_are_not_sent(self):
        for key, tool, status in (
            ("P4", "read_request_evidence", "conflict"), ("P5", "read_request_evidence", "conflict"),
            ("H5", "lookup_rule_registry", "unverified"), ("X3", "read_correlated_events", "conflict")
        ):
            row = self.run_case(key)["evidence"][tool]
            self.assertEqual(row["status"], status)
            self.assertNotIn("data", row)
        self.assertEqual(self.run_case("P5")["evidence"]["read_request_evidence"]["issue"],
                         "quote_range")

    def test_untrusted_input_cannot_become_a_public_search(self):
        incident, keys = self.cases["P1"]
        event = incident.call("read_event", {})["data"]
        for invalid in ({"query": "customer"}, {"signature": "unlisted string"},
                        {"recipient": "other"}, {"waf_vendor": "AWS WAF"}, {"group": "other"},
                        {"cve": "private"}):
            with self.assertRaises(ValueError):
                self.module.public_filters(self.kb, event, {**keys, **invalid})
        packet = self.run_case("P1")["knowledge"]
        self.assertNotIn("req-b24", json.dumps(packet))
        self.assertNotIn("selection=Publish", json.dumps(packet))

    def test_verdict_is_separate_from_rule_and_impact(self):
        rows = self.module.references()
        for a, b in (("P1", "P2"), ("P2", "P3"), ("X1", "X2"), ("X1", "X3")):
            self.assertNotEqual(rows[a]["verdict"], rows[b]["verdict"])
            for field in ("rule_mapping", "server_impact"):
                self.assertEqual(rows[a][field], rows[b][field])
        self.assertEqual(rows["H1"]["verdict"], rows["H5"]["verdict"])
        self.assertNotEqual(rows["H1"]["rule_mapping"], rows["H5"]["rule_mapping"])

    def test_scope_conflict_registry_and_storage(self):
        view = self.run_case("H1")["evidence"]
        event = view["read_event"]["data"]
        for name, section, changes in (
            ("read_collection_history", "collection", {"store_id": "elsewhere"}),
            ("lookup_rule_registry", "registry", {"policy_version": "other"}),
            ("lookup_rule_registry", "registry", {"vendor": "other"}),
        ):
            row = dict(view[name]["data"], binding=event, **changes)
            reply = Incident(event, {section: row}).call(name, {})
            self.assertEqual(reply["status"], "conflict")
            self.assertEqual(reply["conflicting_fields"], list(changes))
            self.assertNotIn("data", reply)

    def test_quote_boundaries_and_non_ascii(self):
        event = self.run_case("H1")["evidence"]["read_event"]["data"]
        def read(span):
            row = {"text": "소개=김", "quote": "김", "binding": event, "span": span}
            return Incident(event, {"request": row}).call("read_request_evidence", {})
        self.assertEqual(read([3, 4])["status"], "available")
        for span in ([-1, 4], [3, 12], [4, 3], [1, 1]):
            self.assertNotIn("data", read(span))
        with self.assertRaises(ValueError):
            read([True, 4])

    def test_review_is_separate_from_full_input(self):
        def run(*options):
            return json.loads(subprocess.check_output([sys.executable, "replay.py", "P2", *options],
                                                      cwd=ROOT))
        full = run("--full")
        self.assertEqual(set(full), {"evidence", "knowledge"})
        review = run("--review")["editorial_reference"]
        self.assertEqual(review["verdict"], "true_positive")
        self.assertNotIn(review["reason"], json.dumps(full, ensure_ascii=False))
