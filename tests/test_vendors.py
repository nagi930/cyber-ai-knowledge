import importlib.util
import unittest
from copy import deepcopy

from knowledge import Knowledge

CVE = "CVE-2025-55182"
PRODUCTS = {"F5": "F5", "PIO": "PIOLINK", "PENTA": "Penta Security", "MON": "MONITORAPP"}
GROUP = "BIG-IP ASM/Advanced WAF"


class VendorScope(unittest.TestCase):
    def test_product_scopes_for_all_tasks(self):
        for task in ("triage", "select", "evaluate"):
            kb = Knowledge(task)
            for key, vendor in PRODUCTS.items():
                with self.subTest(task=task, vendor=vendor):
                    self.assertIn(vendor, kb.explore()["vendors"])
                    args = {"waf_vendor": vendor, "cve": CVE}
                    self.assertEqual(kb.prefetch(waf_vendor=vendor)["retrieval"], "ambiguous")
                    coverage = kb.explore(**args)
                    self.assertEqual(len(coverage["rules"]), 2 if key == "F5" else 0)
                    packet = kb.prefetch(**args)
                    root = coverage["topics"][0]["entry_id"]
                    path = kb.call("trace_basis", {"id": root, **args})
                    self.assertEqual(packet["routes"], [path])
                    ids = {n["id"] for n in path["nodes"]}
                    self.assertIn("RSC-" + key + "-CHECK", ids)
                    self.assertEqual("RSC-" + key + "-TRIAGE" in ids, task == "triage")
                    self.assertTrue({"RSC-COMPARE", "RSC-5", "RSC-7"} <= ids)
                    self.assertTrue(all(n.get("waf_vendor", vendor) == vendor for n in path["nodes"]))
                    self.assertIn("REACT", path["source_ids"])
                    if task == "triage":
                        local = kb.trace("RSC-" + key + "-TRIAGE")
                        self.assertTrue(all(n.get("waf_vendor", vendor) == vendor for n in local["nodes"]))

    def test_non_matching_f5_rule_is_never_a_hit(self):
        kb = Knowledge()
        for arg in ({"signature": "React2Shell"}, {"signature": "missing", "topic": "RSC"},
                    {"signature": "missing", "query": "React2Shell"},
                    {"signature": "missing", "cve": CVE}):
            p = kb.prefetch(waf_vendor="F5", **arg)
            self.assertEqual(p["retrieval"], "context_found")
            self.assertEqual(p["rule_lookup"]["status"], "unmatched")
        self.assertEqual(kb.prefetch(waf_vendor="F5", signature="missing")["retrieval"], "no_match")

    def test_rce_group_and_edition(self):
        kb = Knowledge()
        for sig in ("200204048", "200204050"):
            self.assertEqual(kb.lookup_rule("F5", sig)["status"], "candidate")
            self.assertEqual(kb.lookup_rule("F5", sig, "other")["status"], "group_mismatch")
            p = kb.prefetch(waf_vendor="F5", signature=sig, group=GROUP, cve=CVE)
            self.assertEqual(p["rule_lookup"]["status"], "matched")
            self.assertEqual([n["signature"] for n in p["routes"][0]["nodes"] if "signature" in n], [sig])
        for sig in ("200012097", "200009348", "20020404"):
            self.assertEqual(kb.lookup_rule("F5", sig, GROUP)["status"], "unmatched")

    def test_report_ids_never_become_device_rules(self):
        kb = Knowledge()
        for sig in ("736", "737", "738", "2248"):
            node = kb.read("RSC-MON-" + sig)
            self.assertEqual(node["pattern_scope"], "generic" if sig == "2248" else "rsc")
            for vendor in PRODUCTS.values():
                self.assertEqual(kb.lookup_rule(vendor, sig)["status"], "unmatched")
        for key in ("PIO", "MON", "PENTA"):
            self.assertEqual(kb.lookup_rule(PRODUCTS[key], "200204048")["status"], "unmatched")


@unittest.skipUnless(importlib.util.find_spec("yaml"), "install editor requirements")
class VendorExamples(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from compare_vendors import compare, read_example
        cls.config = read_example("vendors.md")
        cls.rows = list(compare())

    def test_same_request_and_outcome_for_each_condition(self):
        self.assertEqual(len(self.rows), 16)
        basis = {"F5": "signature", "PIO": "announcement", "PENTA": "analysis", "MON": "report_rsc"}
        reasons = {"X1": "restoration_attempt", "X2": "format_error",
                   "X3": "conflicting_evidence", "X0": "missing_processing"}
        first = self.rows[0][1]["evidence"]
        for row, result in self.rows:
            obs = result["evidence"]
            self.assertEqual(obs["read_request_evidence"], first["read_request_evidence"])
            self.assertEqual(obs["read_asset_context"], first["read_asset_context"])
            self.assertEqual(row["public_basis"], basis[row["key"]])
            self.assertEqual(row["reason"], reasons[row["case"]])
            self.assertEqual(row["request"], "시도 근거 있음" if row["case"] == "X1" else "판단 보류")
            self.assertEqual(row["asset"], "최초 공지 조건 일치")
            self.assertEqual(row["local_rule"], "미확인")
            self.assertEqual(row["production_execution"], "미확인")
            if row["case"] == "X3":
                self.assertNotIn("data", obs["read_correlated_events"])
            for field in ("ruleset", "rule_ref"):
                self.assertEqual(field in obs["read_event"]["data"], row["key"] == "F5")

    def test_processing_is_required(self):
        from compare_vendors import assess
        for row, original in self.rows[:4]:
            profile = self.config["profiles"][row["key"]]
            for key, value in (("field", "body.label"), ("control", None)):
                result = deepcopy(original)
                obs = result["evidence"]["read_correlated_events"]["data"]["observation"]
                obs[key] = value
                self.assertEqual(assess(result, profile)["request"], "판단 보류")
            result = deepcopy(original)
            result["evidence"]["read_asset_context"]["data"]["version"] = "unknown"
            result["evidence"]["read_event"]["data"]["action"] = "ALLOW"
            self.assertEqual(assess(result, profile)["asset"], "영향 조건 미확인")
            self.assertEqual(assess(result, profile)["reason"], "restoration_attempt")

    def test_only_report_scope_changes(self):
        from compare_vendors import assess
        profile = self.config["profiles"]["MON"]
        result = next(r for row, r in self.rows if row["key"] == "MON")
        for pattern, kind in (("2248", "report_generic"), ("738", "report_rsc"), ("999", "unverified")):
            row = assess(result, dict(profile, report_pattern=pattern))
            self.assertEqual(row["public_basis"], kind)
            self.assertEqual(row["reason"], "restoration_attempt")
            self.assertEqual(row["local_rule"], "미확인")
