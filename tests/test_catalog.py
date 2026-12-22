import importlib.util
import json
import re
import unittest

from knowledge import Knowledge, ROOT, load


class CatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.kb = Knowledge()

    def test_all_markdown_files(self):
        ids = set()
        for folder in ("L1", "L2", "L3", "L4", "sources", "examples", "authoring", ""):
            files = (ROOT / folder).rglob("*.md") if folder else ROOT.glob("*.md")
            for path in files:
                text = path.read_text(encoding="utf-8")
                self.assertRegex(text, r"\A---\nid: \S+\n", str(path))
                frontmatter, body = text[4:].split("\n---\n", 1)
                key = frontmatter.splitlines()[0].split(": ", 1)[1]
                self.assertNotIn(key, ids)
                ids.add(key)
                self.assertTrue(body.strip().startswith("# "), str(path))
                for target in re.findall(r"\]\(([^)]+)\)", body):
                    if not target.startswith("https://"):
                        self.assertTrue((path.parent / target.split("#")[0]).exists(), (path, target))

    @unittest.skipUnless(importlib.util.find_spec("yaml"), "install editor requirements")
    def test_rebuild(self):
        import build
        for name, expected in build.generate().items():
            self.assertEqual((ROOT / name).read_text(encoding="utf-8"), expected, name)
        with self.assertRaises(ValueError):
            build.parse("---\nid: A\nid: B\n---\n# Example")

    def test_no_metadata_in_prompt(self):
        for task in self.kb.catalog["tasks"]:
            prompt = Knowledge(task).start()["system"]
            self.assertTrue(prompt.startswith("# "))
            self.assertNotIn("status: draft", prompt)
            self.assertIn("explore_catalog", prompt)

    def test_multiple_axes(self):
        for task in self.kb.catalog["tasks"]:
            kb = Knowledge(task)
            for cve, node in kb.cves.items():
                with self.subTest(task=task, cve=cve):
                    overview = kb.call("explore_catalog", {"cve": cve.lower()})
                    self.assertEqual([a["id"] for a in overview["advisories"]], [node["id"]])
                    self.assertEqual([r["topic"] for r in overview["topics"]], [node["topic"]])
                    entry = overview["topics"][0]["entry_id"]
                    trace = kb.call("trace_basis", {"id": entry, "cve": cve})
                    self.assertEqual(kb.prefetch(cve=cve)["routes"], [trace])
                    self.assertEqual(kb.prefetch(query=cve)["routes"], [trace])
                    self.assertEqual({r["cve"] for r in trace["nodes"] if "cve" in r}, {cve})
                    for r in trace["nodes"]:
                        if "signature" in r:
                            self.assertIn(cve, r["cves"])
                    if task == "triage":
                        self.assertNotIn("example", kb.prefetch(cve=cve))
        self.assertFalse(self.kb.explore(cve="CVE-2021-4422")["topics"])
        self.assertFalse(self.kb.explore(topic="SQLI", cve="CVE-2021-44228")["topics"])

    def test_rule_scoping_and_direct_evidence(self):
        for task in self.kb.catalog["tasks"]:
            kb = Knowledge(task)
            for item in kb.rules.values():
                with self.subTest(task=task, rule=item["fact"]):
                    args = {k: item[k] for k in ("waf_vendor", "signature", "group")}
                    hit = kb.call("lookup_rule", args)
                    self.assertEqual(hit["status"], "matched")
                    direct = kb.call("trace_basis", {"id": hit["entry_id"], "rule_id": item["fact"]})
                    self.assertEqual(kb.prefetch(**args)["routes"], [direct])
                    nodes = direct["nodes"]
                    self.assertEqual([n["id"] for n in nodes if "signature" in n], [item["fact"]])
                    self.assertEqual({n["cve"] for n in nodes if n.get("cve")}, set(item["cves"]))
                    self.assertEqual({n["level"] for n in nodes}, {"L1", "L2", "L3", "L4"})
                    ids = {n["id"] for n in nodes}
                    for row in nodes:
                        self.assertTrue(set(row["basis"]) <= ids)
                    for cve in item["cves"]:
                        self.assertIn(kb.cves[cve]["id"], kb.read(item["fact"])["basis"])
                        selected = kb.prefetch(cve=cve, **args)["routes"][0]
                        self.assertEqual({r["cve"] for r in selected["nodes"] if r.get("cve")}, {cve})

    def test_generic_is_not_specific(self):
        overview = self.kb.explore(waf_vendor="f5", cve="CVE-2021-44228")
        self.assertEqual({r["signature"] for r in overview["rules"]}, {"200104768", "200104769"})
        generic = self.kb.prefetch(waf_vendor="F5", signature="200004450", cve="CVE-2021-44228")
        self.assertEqual(generic["retrieval"], "unverified_mapping")
        self.assertFalse(generic["routes"])
        self.assertFalse(self.kb.explore(cve="CVE-2023-34362", waf_vendor="AWS WAF")["rules"])
        self.assertEqual(self.kb.prefetch(cve="CVE-2023-34362", waf_vendor="AWS WAF")["retrieval"],
                         "no_match")

    def test_partial_ids_and_version(self):
        coverage = self.kb.explore(waf_vendor="Cloudflare", cve="CVE-2025-55182")
        self.assertEqual([n["id"] for n in coverage["references"]], ["RSC-1"])
        self.assertFalse(coverage["rules"])
        self.assertEqual(self.kb.lookup_rule("Cloudflare", "ce6311bb")["status"], "unmatched")
        self.assertIn("레거시", self.kb.lookup_rule("Cloudflare", "100706")["rule"]["edition"])
        self.assertEqual(self.kb.lookup_rule("OWASP CRS", "941100")["rule"]["edition"], "v4.10.0")

    def test_vendor_scope(self):
        for vendor in self.kb.explore()["vendors"]:
            for t in self.kb.explore(waf_vendor=vendor)["topics"]:
                args = {"waf_vendor": vendor, "topic": t["topic"]}
                nodes = self.kb.prefetch(**args)["routes"][0]["nodes"]
                self.assertEqual({r["waf_vendor"] for r in nodes if "waf_vendor" in r}, {vendor})
        self.assertEqual(self.kb.prefetch(waf_vendor="AWS WAF")["retrieval"], "ambiguous")
        self.assertFalse(self.kb.prefetch(waf_vendor="Unknown", topic="SSRF")["routes"])

    def test_failed_lookup_keeps_vendor_scope(self):
        for task in self.kb.catalog["tasks"]:
            kb = Knowledge(task)
            for lookup, status in [
                ({"waf_vendor": "Cloudflare", "signature": "5fb92fba"}, "unmatched"),
                ({"waf_vendor": "AWS WAF", "signature": "ReactJSRCE_BODY",
                  "group": "unknown"}, "group_mismatch"),
            ]:
                vendor = lookup["waf_vendor"]
                root = kb.entries["RSC"]["id"]
                for fallback in ({"topic": "RSC"}, {"query": "React2Shell"},
                                 {"cve": "CVE-2025-55182"}, {"query": "CVE-2025-55182"}):
                    with self.subTest(task=task, vendor=vendor, fallback=fallback):
                        packet = kb.prefetch(**lookup, **fallback)
                        self.assertEqual(packet["rule_lookup"], {"status": status})
                        self.assertEqual(packet["retrieval"], "context_found")
                        filters = {"id": root, "waf_vendor": vendor}
                        if "CVE-2025-55182" in fallback.values():
                            filters["cve"] = "CVE-2025-55182"
                        self.assertEqual(packet["routes"], [kb.call("trace_basis", filters)])
                        self.assertEqual({n["waf_vendor"] for n in packet["routes"][0]["nodes"]
                                          if "waf_vendor" in n}, {vendor})
                self.assertEqual(kb.prefetch(**lookup)["retrieval"], "no_match")

    def test_no_cross_vendor_sources(self):
        vendors = {"AWS": "AWS WAF", "Cloudflare": "Cloudflare", "F5": "F5",
                   "OWASP CRS": "OWASP CRS"}
        for task in self.kb.catalog["tasks"]:
            kb = Knowledge(task)
            for vendor in kb.explore()["vendors"]:
                for entry in kb.explore(waf_vendor=vendor)["topics"]:
                    with self.subTest(task=task, vendor=vendor, topic=entry["topic"]):
                        p = kb.prefetch(waf_vendor=vendor, topic=entry["topic"])
                        foreign = [s["id"] for s in p["sources"] if s["publisher"] in vendors
                                   and vendors[s["publisher"]] != vendor]
                        self.assertEqual(foreign, [])
                        if task != "triage":
                            example_vendor = kb.pair(entry["topic"])["fixed"].get("vendor")
                            self.assertEqual("example" in p, example_vendor in (None, vendor))

    def test_missing_rule_cannot_expand_to_unrelated_vendor(self):
        for task in self.kb.catalog["tasks"]:
            kb = Knowledge(task)
            for fallback in ({"query": "React2Shell"}, {"topic": "RSC"},
                             {"cve": "CVE-2025-55182"}):
                p = kb.prefetch(waf_vendor="F5", signature="missing", **fallback)
                self.assertEqual(p["retrieval"], "no_match")
                self.assertEqual(p["rule_lookup"]["status"], "unmatched")
                self.assertFalse(p["routes"] or p["sources"] or p["choices"])
                self.assertNotIn("example", p)

    def test_export_bounds(self):
        entries = load("examples/console-catalog.json")["entries"]
        self.assertLessEqual(len(entries), 200)
        self.assertLessEqual(len(json.dumps(entries, ensure_ascii=False, sort_keys=True,
                                            separators=(",", ":")).encode()), 262144)
        for row in entries:
            self.assertNotIn("demo-", row["signature_explanation"])
