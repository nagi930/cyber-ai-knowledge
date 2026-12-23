"""An optional, loss-aware view of the current management route."""
import json
import subprocess
import sys
import unittest

from knowledge import Knowledge, ROOT, TASKS


class CompactView(unittest.TestCase):
    def test_current_route_keeps_criteria_and_source_bodies(self):
        for task in TASKS:
            full = Knowledge(task)
            short = Knowledge(task, view="compact")
            original = full.prefetch()
            packet = short.prefetch()
            a, b = original["route"], packet["route"]
            self.assertEqual(a["sources"], b["sources"])
            self.assertEqual(short.trace(b["root"]), a)
            self.assertEqual(packet["readiness"], original["readiness"])
            self.assertEqual(packet["tools"], [])
            for section in ("nodes", "shared"):
                self.assertEqual([r["id"] for r in a[section]], [r["id"] for r in b[section]])
                for row in b[section]:
                    before = short.read(row["id"])
                    if row["id"] == b["root"]:
                        self.assertEqual(row["content_in"], "system")
                        self.assertIn(before["content"], packet["system"])
                    elif row.get("level") == "L3":
                        self.assertEqual(row["content"], before["content"].split("\n## 함께 읽을 원본\n")[0].rstrip())
                        self.assertIn("## 보류와 재검토", row["content"])
                    elif row.get("partial"):
                        self.assertTrue(before["content"].startswith(row["excerpt"]))
                        self.assertNotIn("content", row)
            self.assertLess(len(json.dumps(packet)), len(json.dumps(original)))
            self.assertEqual(short.prefetch(), packet)

    def test_explicit_document_in_full(self):
        kb = Knowledge("register", view="compact")
        self.assertEqual(kb.call("trace_basis", {"id": "KM-MATCH"}), kb.trace("KM-MATCH"))
        self.assertEqual(kb.call("read_source", {"id":"SRC-WORK"}), Knowledge().source("SRC-WORK"))
        self.assertEqual(kb.call("read_knowledge", {"id":"KM-ID"}), Knowledge().read("KM-ID"))

    def test_rank_order_and_cli(self):
        a, b = Knowledge(), Knowledge(view="compact")
        for q in ("문서 ID", "변경", "출처", "비어있는질문"):
            full, short = a.search(query=q), b.search(query=q)
            for field in ("results", "source_hits"):
                self.assertEqual([r["id"] for r in full[field]], [r["id"] for r in short[field]])
                self.assertTrue(all("path" not in r and "score" not in r for r in short[field]))
        program = ROOT / b.start()["runner"]
        data = subprocess.check_output([sys.executable, "-B", str(program), "--view", "compact", "prefetch"])
        self.assertEqual(json.loads(data), b.prefetch())

    def test_invalid_view_and_override(self):
        with self.assertRaisesRegex(ValueError,"invalid view"):
            Knowledge(view="hidden")
        with self.assertRaises(ValueError):
            Knowledge(view="compact").call("trace_basis", {"id":"KM-REGISTER","view":"full"})
