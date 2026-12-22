import json
import unittest

from knowledge import Knowledge, load


class ToolTests(unittest.TestCase):
    def setUp(self):
        self.kb = Knowledge()

    def test_catalog_coverage(self):
        nodes = set()
        sources = set()
        for task in self.kb.catalog["tasks"]:
            kb = Knowledge(task)
            all_paths = set()
            for topic in kb.topics:
                start = kb.start()
                self.assertEqual(start["task"], task)
                self.assertEqual(start["tools"], list(kb.tools.values()))
                entry = kb.entries[topic]
                path = kb.call("trace_basis", {"id": entry["id"]})
                self.assertEqual({i["level"] for i in path["nodes"]}, {"L1", "L2", "L3", "L4"})
                self.assertIn("반례", {i["type"] for i in path["nodes"]})
                for i in path["nodes"]:
                    self.assertEqual(i["topic"], topic)
                    self.assertEqual(i.get("task", task), task)
                    nodes.add(i["id"])
                    all_paths.add(i["id"])
                sources.update(path["source_ids"])
            self.assertTrue(set(kb.entries[t]["id"] for t in kb.topics) <= all_paths)
        self.assertEqual(nodes, {i["id"] for i in load("L4/procedures.json")} |
                         {n for n, row in self.kb.nodes.items() if row["level"] != "L4"})
        self.assertEqual(sources, set(self.kb.sources))

    def test_worker_and_direct_tool_agree(self):
        for task in self.kb.catalog["tasks"]:
            kb = Knowledge(task)
            for topic in kb.topics:
                with self.subTest(task=task, topic=topic):
                    hits = kb.call("search_knowledge", {"level": "L4", "topic": topic})
                    self.assertEqual(len(hits["results"]), 1)
                    root = hits["results"][0]["entry_id"]
                    direct = kb.call("trace_basis", {"id": root})
                    worker = kb.prefetch(topic=topic)
                    self.assertEqual(worker["tools"], [])
                    self.assertEqual(worker["routes"], [direct])
                    self.assertEqual({s["id"] for s in worker["sources"]}, set(direct["source_ids"]))
                    self.assertEqual(worker["system"], kb.start()["system"])

    def test_isolation(self):
        for name, params in [
            ("read_example_pair", {"topic": "SQLI"}),
            ("read_knowledge", {"id": "SQLI-7"}),
            ("read_knowledge", {"id": "SQLI-9"}),
            ("trace_basis", {"id": "RSC-11"}),
            ("trace_basis", {"id": "RSC-12"}),
        ]:
            with self.assertRaises(ValueError):
                self.kb.call(name, params)
        self.assertNotIn("example", self.kb.prefetch(topic="RSC"))
        self.assertNotIn("read_example_pair", self.kb.tools)
        self.assertEqual(self.kb.search(kind="평가 기준")["results"], [])

    def test_pairs_are_synthetic(self):
        for task in ("select", "evaluate"):
            kb = Knowledge(task)
            for topic in kb.topics:
                pair = kb.call("read_example_pair", {"topic": topic})
                self.assertTrue(pair["synthetic"])
                self.assertNotIn("expected_verdict", json.dumps(pair))
                self.assertEqual(pair, kb.prefetch(topic=topic)["example"])

    def test_vendor_and_group(self):
        lookup = self.kb.lookup_rule
        self.assertEqual(lookup(" aws waf ", " SQLi_BODY ")["status"], "candidate")
        self.assertEqual(lookup("AWS WAF", "SQLi_BODY", "unknown")["status"], "group_mismatch")
        for sig in ("sqli_body", "SQLi", "awswaf:managed:aws:sql-database:SQLi_Body"):
            self.assertEqual(lookup("AWS WAF", sig)["status"], "unmatched")
        self.assertEqual(lookup("Cloudflare", "5fb92fba")["status"], "unmatched")
        self.assertEqual(lookup("Other WAF", "SQLi_BODY")["status"], "unmatched")

    def test_console_catalog(self):
        entries = load("examples/console-catalog.json")["entries"]
        rules = load("L1/rules.json")
        self.assertEqual([(r["waf_vendor"], r["signature"]) for r in entries],
                         [(r["waf_vendor"], r["signature"]) for r in rules])
        for entry, rule in zip(entries, rules):
            response = self.kb.prefetch(waf_vendor=entry["waf_vendor"], signature=entry["signature"],
                                        group=rule["group"])
            self.assertEqual(response["rule_lookup"]["status"], "matched")
            self.assertIn(rule["fact"], [i["id"] for i in response["routes"][0]["nodes"]])
            self.assertLessEqual(len(entry["signature_explanation"]), 2000)
            self.assertLessEqual(len(entry["reference_source"]), 1000)
            self.assertIn(rule["group"], entry["signature_explanation"])
            self.assertTrue(set(entry["reference_source"].splitlines()) <=
                            {s["url"] for s in response["sources"]})

    def test_query(self):
        for q, t in (("cve-2025-55182", "RSC"), ("CWE-89", "SQLI"),
                     ("크로스 사이트 스크립팅", "XSS"), ("SQLi_BODY", "SQLI")):
            self.assertEqual({n["topic"] for n in self.kb.search(q)["results"]}, {t})
        self.assertFalse(self.kb.search("CWE-8")["results"])
        self.assertEqual(self.kb.search("XSS", "XSS", "L3", "반례")["results"][0]["id"], "XSS-5")

    def test_no_silent_resolution(self):
        ambiguous = self.kb.prefetch(waf_vendor="AWS WAF", signature="SQLi_BODY", topic="XSS")
        self.assertEqual(ambiguous["retrieval"], "ambiguous")
        self.assertEqual(ambiguous["routes"], [])
        unknown = self.kb.prefetch(waf_vendor="Cloudflare", signature="5fb92fba")
        self.assertEqual(unknown["retrieval"], "no_match")
        self.assertNotIn("5fb92fba", json.dumps(unknown))
        resolved = self.kb.prefetch(waf_vendor="Cloudflare", signature="5fb92fba", query="React2Shell")
        self.assertEqual(resolved["rule_lookup"]["status"], "unmatched")
        self.assertEqual(resolved["retrieval"], "context_found")

    def test_corrections(self):
        record = self.kb.call("read_source", {"id": "CF-1205A"})
        self.assertEqual([r["id"] for r in record["records"]], ["CF-1205A", "CF-1205B"])
        self.kb.sources["CF-1205B"]["superseded_by"] = "CF-1205A"
        with self.assertRaises(ValueError):
            self.kb.source("CF-1205A")

    def test_reject_invalid_calls(self):
        for name, args in [("exec", {}), ("search_knowledge", {"payload": "ignored"}),
                           ("search_knowledge", {"query": " "}), ("read_source", {}),
                           ("read_knowledge", {"id": "../catalog.json"}),
                           ("lookup_rule", {"waf_vendor": "AWS WAF", "signature": "a\nb"}),
                           ("search_knowledge", {"query": "x" * 129})]:
            with self.assertRaises(ValueError):
                self.kb.call(name, args)

    def test_fail_on_broken_links(self):
        self.kb.nodes["RSC-1"]["basis"] = ["RSC-8"]
        with self.assertRaises(ValueError):
            self.kb.trace("RSC-8")
        self.kb.nodes["RSC-1"]["basis"] = ["absent"]
        with self.assertRaises(ValueError):
            self.kb.validate()


if __name__ == "__main__":
    unittest.main()
