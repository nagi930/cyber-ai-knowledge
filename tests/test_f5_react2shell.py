"""Verify the F5 reader example against the offline fixtures and scoped product paths."""
import importlib.util
import json
import re
import shlex
import unittest

from taxonomy import TASK_FOLDERS

from knowledge import Knowledge, ROOT

TASKS = {
    "triage": ("RSC-10", "RSC-F5-TRIAGE"),
    "evaluate": ("RSC-11", "RSC-F5-EVALUATE"),
    "select": ("RSC-12", "RSC-F5-SELECT"),
}
GROUP = "BIG-IP ASM/Advanced WAF"
CVE = "CVE-2025-55182"


class F5Paths(unittest.TestCase):
    def test_each_task_reaches_its_own_procedure_and_original_sources(self):
        for task, (root, procedure) in TASKS.items():
            kb = Knowledge(task)
            for signature in ("200204048", "200204050"):
                with self.subTest(task=task, signature=signature):
                    args = dict(waf_vendor="F5", signature=signature, group=GROUP)
                    hit = kb.call("lookup_rule", args)
                    self.assertEqual(hit["entry_id"], root)
                    fact = hit["rule"]["fact"]
                    path = kb.call("trace_basis", dict(id=root, rule_id=fact, waf_vendor="F5", cve=CVE))
                    packet = kb.prefetch(**args, cve=CVE)
                    self.assertEqual(packet["routes"], [path])
                    nodes = {n["id"]: n for n in path["nodes"]}
                    self.assertEqual({i for i, n in nodes.items() if n["level"] == "L4"}, {root, procedure})
                    self.assertIn(procedure, nodes[root]["basis"])
                    self.assertIn("RSC-F5-CHECK", nodes[procedure]["basis"])
                    self.assertIn("RSC-F5-FLOW", nodes["RSC-F5-CHECK"]["basis"])
                    self.assertTrue({fact, "RSC-F5-LOG", "RSC-F5-POLICY", "RSC-F5-SCOPE"}
                                    <= set(nodes["RSC-F5-FLOW"]["basis"]))
                    self.assertEqual([i for i, n in nodes.items() if "signature" in n], [fact])
                    self.assertIn("F5-RSC", nodes[fact]["source_ids"])
                    self.assertIn("F5-ASM-FIELDS", nodes["RSC-F5-LOG"]["source_ids"])
                    self.assertTrue({"F5-ASM-STAGING", "F5-ASM-BLOCK", "F5-ASM-UPDATE"}
                                    <= set(nodes["RSC-F5-POLICY"]["source_ids"]))
                    self.assertEqual(set(path["source_ids"]), {s["id"] for s in packet["sources"]})
                    self.assertNotIn("example", packet)

    def test_no_other_vendor_or_task_can_read_the_f5_procedure_by_tracing(self):
        for task, (root, procedure) in TASKS.items():
            kb = Knowledge(task)
            for other, (_, other_id) in TASKS.items():
                if other != task:
                    with self.assertRaises(ValueError):
                        kb.call("read_knowledge", {"id": other_id})
            for vendor in ("PIOLINK", "MONITORAPP", "Penta Security", "AWS WAF", "Cloudflare"):
                path = kb.trace(root, waf_vendor=vendor, cve=CVE)
                self.assertFalse(any(n.get("waf_vendor") == "F5" for n in path["nodes"]))
                self.assertFalse(any(i.startswith("F5-") for i in path["source_ids"]))
                with self.assertRaises(ValueError):
                    kb.trace(procedure, waf_vendor=vendor, cve=CVE)

    def test_index_has_one_f5_row_for_three_tasks(self):
        lines = (ROOT / "INDEX.md").read_text(encoding="utf-8").splitlines()
        rows = [line for line in lines if line.startswith("| F5 |")]
        self.assertEqual(len(rows), 1)
        for task, (_, procedure) in TASKS.items():
            path = Knowledge(task).read(procedure)["path"]
            self.assertTrue(path.startswith(f"L4/cybersecurity/react2shell/{TASK_FOLDERS[task]}/"))
            self.assertIn(f"({path})", rows[0])


@unittest.skipUnless(importlib.util.find_spec("yaml"), "install editor requirements")
class F5Walkthrough(unittest.TestCase):
    def test_printed_input_and_queries_match_replay(self):
        from build import parse
        from compare_vendors import compare

        meta, _, body = parse((ROOT / "examples/f5-react2shell.md").read_text(encoding="utf-8"))
        self.assertIs(meta["synthetic"], True)
        excerpt = json.loads(body.split("```json\n")[1].split("\n```")[0])
        # Parse the two public lookup examples as data, never execute shell text.
        commands = [shlex.split(line) for line in body.splitlines()
                    if line.startswith("python3 knowledge.py call ")]
        self.assertEqual([cmd[3] for cmd in commands], ["lookup_rule", "trace_basis"])
        kb = Knowledge()
        hit, route = [kb.call(cmd[3], json.loads(cmd[4])) for cmd in commands]
        examples = {row["case"]: (row, result) for row, result in compare() if row["key"] == "F5"}
        self.assertEqual(set(examples), {"X0", "X1", "X2", "X3"})
        for key, (row, result) in examples.items():
            with self.subTest(case=key):
                evidence = result["evidence"]
                event = evidence["read_event"]["data"]
                self.assertEqual(meta["group_id"], event["capture_id"])
                self.assertEqual(excerpt, {k: event[k] for k in excerpt})
                self.assertIsNone(excerpt["match_location"])
                self.assertEqual(evidence["lookup_rule_registry"]["status"], "not_provided")
                self.assertEqual(row["basis_id"], hit["rule"]["fact"])
                self.assertEqual(result["knowledge"]["routes"], [route])
                self.assertEqual(row["local_rule"], "미확인")
                self.assertEqual(row["production_execution"], "미확인")
                self.assertEqual(row["request"], "시도 근거 있음" if key == "X1" else "판단 보류")
