"""Keep the React2Shell demonstration out of reusable knowledge and search results."""
import json
from pathlib import Path
import re
import unittest

from knowledge import Knowledge

ROOT = Path(__file__).resolve().parents[1]
# Distinctive literals from the exercises. Actual release dates, times in source
# references, product numbers and the concept of a synthetic test remain valid.
EXERCISE = re.compile(
    r"(?:15|오후\s*3)\s*(?:시\s*|:)(?:21|30)(?![0-9])"
    r"|demo-rsc-vendors|req-c3[12](?![a-z0-9])|help-demo|POST\s+/help(?![a-z0-9])"
    r"|label=Guide|note=May&mode=Preview|body\.argument"
    r"|교대 보고 예시|이 합성 사건|이 실습에서|examples/(?:incidents|pairs|vendors)",
    re.IGNORECASE,
)
QUESTION = re.compile(r"^#{1,6}\s+.*(?:[?？]|(?:는가|인가|할까|일까|나요|까요)\s*$)", re.M)


class KnowledgeBoundary(unittest.TestCase):
    def test_identifiers_followed_by_korean_particles(self):
        for text in ("요청은 req-c31이다.", "POST /help에서", "15:21에", "오후 3시 21분의"):
            self.assertRegex(text, EXERCISE)

    def test_markdown_and_indexed_content(self):
        for task in ("triage", "evaluate", "select"):
            kb = Knowledge(task)
            self.assertNotRegex(kb.prompt, EXERCISE)
            for record in kb.nodes.values():
                if record.get("topic") != "RSC":
                    continue
                with self.subTest(task=task, id=record["id"]):
                    raw = (ROOT / record["path"]).read_text(encoding="utf-8")
                    self.assertNotRegex(raw, EXERCISE)
                    self.assertNotRegex(raw, QUESTION)
                    self.assertNotRegex(json.dumps(record, ensure_ascii=False), EXERCISE)
                    self.assertTrue(set(record["source_ids"]) <= kb.sources.keys())
                    self.assertTrue(set(record["basis"]) <= kb.nodes.keys())

    def test_vendor_routes_reference_knowledge_and_sources_only(self):
        for task in ("triage", "evaluate", "select"):
            kb = Knowledge(task)
            for vendor in ("F5", "PIOLINK", "Penta Security", "MONITORAPP"):
                with self.subTest(task=task, vendor=vendor):
                    packet = kb.prefetch(waf_vendor=vendor, cve="CVE-2025-55182")
                    route, = packet["routes"]
                    self.assertEqual({n["level"] for n in route["nodes"]}, {"L1", "L2", "L3", "L4"})
                    for n in route["nodes"]:
                        self.assertEqual(Path(n["path"]).parts[0], n["level"])
                    for source in packet["sources"]:
                        self.assertEqual(Path(source["path"]).parts[0], "sources")
                    self.assertNotRegex(json.dumps(packet, ensure_ascii=False), EXERCISE)

    def test_public_identifiers_and_dates_are_preserved(self):
        nodes = Knowledge().nodes
        for signature in ("200204048", "200204050"):
            self.assertEqual(nodes["F5-" + signature]["signature"], signature)
        for number in ("736", "737", "738", "2248"):
            n = nodes["RSC-MON-" + number]
            self.assertEqual(n["pattern_id"], number)
            self.assertEqual(n["pattern_scope"], "generic" if number == "2248" else "rsc")
        self.assertIn("2025년 12월 5일", nodes["RSC-PIO-NOTICE"]["content"])
        self.assertIn("PIO-RSC", nodes["RSC-PIO-NOTICE"]["source_ids"])
        self.assertIn("19.1.1", nodes["RSC-5"]["initial_versions"])
