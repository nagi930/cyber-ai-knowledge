"""Keep reader examples and task-specific routes consistent with the offline replay."""
import importlib.util
import json
import shlex
import unittest

from taxonomy import TASK_FOLDERS

from knowledge import Knowledge, ROOT

CVE = "CVE-2025-55182"
VENDORS = {
    "PIO": ("PIOLINK", {"NOTICE": {"PIO-RSC"}, "LOG": {"PIO-LOGS", "PIO-ENGINE", "PIO-WFK"},
                        "APPLY": {"PIO-PAIR", "PIO-LOGS"}}),
    "PENTA": ("Penta Security", {"TOPIC": {"PENTA-RSC", "PENTA-COCEP"}, "LOG": {"PENTA-LOG"},
                                 "POLICY": {"PENTA-FAQ"}}),
    "MON": ("MONITORAPP", {"SCOPE": {"MON-PRODUCT"}, "LOG": {"MON-VE5", "MON-VE6"},
                           **{n: {"MON-EN", "MON-REPORT"} for n in ("736", "737", "738", "2248")}}),
}
ROOTS = {"triage": "RSC-10", "evaluate": "RSC-11", "select": "RSC-12"}


class TaskRoutes(unittest.TestCase):
    def test_each_task_reaches_its_own_guidance_and_public_evidence(self):
        for task, root in ROOTS.items():
            kb = Knowledge(task)
            for key, (vendor, refs) in VENDORS.items():
                with self.subTest(task=task, vendor=vendor):
                    prefix = f"RSC-{key}-"
                    path = kb.call("trace_basis", dict(id=root, waf_vendor=vendor, cve=CVE))
                    packet = kb.prefetch(waf_vendor=vendor, cve=CVE)
                    self.assertEqual([path], packet["routes"])
                    nodes = {n["id"]: n for n in path["nodes"]}
                    step = prefix + task.upper()
                    self.assertEqual({i for i, n in nodes.items() if n["level"] == "L4"}, {root, step})
                    self.assertIn(step, nodes[root]["basis"])
                    self.assertIn(prefix + "CHECK", nodes[step]["basis"])
                    self.assertIn(prefix + "FLOW", nodes[prefix + "CHECK"]["basis"])
                    self.assertFalse(any("signature" in n for n in nodes.values()))
                    self.assertNotIn("example", packet)
                    self.assertNotIn("rule_lookup", packet)
                    for short_id, sources in refs.items():
                        fact = prefix + short_id
                        self.assertIn(fact, nodes[prefix + "FLOW"]["basis"])
                        self.assertEqual("L1", nodes[fact]["level"])
                        self.assertTrue(sources <= set(nodes[fact]["source_ids"]), fact)
                        self.assertTrue(sources <= set(path["source_ids"]))
                    self.assertEqual(set(path["source_ids"]), {s["id"] for s in packet["sources"]})
                    for other in {*VENDORS, "F5"} - {key}:
                        self.assertFalse(any(i.startswith(other + "-") for i in path["source_ids"]))
                    for other in set(ROOTS) - {task}:
                        with self.assertRaises(ValueError):
                            kb.call("read_knowledge", {"id": prefix + other.upper()})

    def test_index_has_a_single_row_with_all_three_procedures(self):
        lines = (ROOT / "INDEX.md").read_text(encoding="utf-8").splitlines()
        for key, (name, _) in VENDORS.items():
            rows = [line for line in lines if line.startswith("| " + name + " |")]
            self.assertEqual(len(rows), 1)
            for task in ROOTS:
                path = Knowledge(task).read(f"RSC-{key}-{task.upper()}")["path"]
                self.assertTrue(path.startswith(f"L4/cybersecurity/react2shell/{TASK_FOLDERS[task]}/"))
                self.assertIn(f"({path})", rows[0])


@unittest.skipUnless(importlib.util.find_spec("yaml"), "install editor requirements")
class PrintedCases(unittest.TestCase):
    def test_readers_can_reproduce_the_input_and_public_lookups(self):
        from build import parse
        from compare_vendors import compare, read_example

        config = read_example("vendors.md")
        rows = list(compare())
        kb = Knowledge("triage")
        for key, (vendor, _) in VENDORS.items():
            path = ROOT / "examples" / config["walkthroughs"][key]
            meta, _, body = parse(path.read_text(encoding="utf-8"))
            self.assertIs(meta["synthetic"], True)
            self.assertEqual(meta["group_id"], config["group_id"])
            self.assertEqual(meta["waf_vendor"], vendor)
            event = json.loads(body.split("```json\n")[1].split("\n```")[0])
            self.assertNotIn("report_pattern", event)
            self.assertNotIn("rule_ref", event)
            self.assertIsNone(event["match_location"])
            args = [shlex.split(line) for line in body.splitlines() if line.startswith("python3 knowledge.py ")]
            self.assertEqual(len(args), 2)
            trace = kb.call(args[0][3], json.loads(args[0][4]))
            prefetch = kb.prefetch(**json.loads(args[1][3]))
            self.assertEqual([trace], prefetch["routes"])
            for task in ROOTS:
                procedure = Knowledge(task).read(f"RSC-{key}-{task.upper()}")
                self.assertIn(f"../{procedure['path']})", body)
            for row, result in rows:
                if row["key"] != key:
                    continue
                with self.subTest(vendor=key, variant=row["case"]):
                    evidence = result["evidence"]
                    self.assertEqual(event, evidence["read_event"]["data"])
                    self.assertIn(evidence["read_request_evidence"]["data"]["text"], body)
                    self.assertEqual(result["knowledge"]["routes"], [trace])
                    self.assertIn("| " + row["case"] + " |", body)
                    self.assertEqual(evidence["lookup_rule_registry"]["status"], "not_provided")
                    self.assertEqual(evidence["read_collection_history"]["status"], "not_provided")
                    self.assertEqual(row["production_execution"], "미확인")
                    self.assertEqual(row["local_rule"], "미확인")

    def test_reference_choice_never_changes_observed_processing(self):
        from compare_vendors import compare, read_example, assess

        profile = read_example("vendors.md")["profiles"]["MON"]
        for row, replay in compare():
            if row["key"] != "MON":
                continue
            for number in ("736", "737", "738", "2248"):
                changed = assess(replay, dict(profile, report_pattern=number))
                self.assertEqual(changed["basis_id"], "RSC-MON-" + number)
                self.assertEqual(changed["public_basis"], "report_generic" if number == "2248" else "report_rsc")
                for field in ("action", "reason", "request", "production_execution", "local_rule"):
                    self.assertEqual(changed[field], row[field])

    def test_comparison_tables_match_each_walkthrough_without_changing_the_input(self):
        from build import parse

        base = ROOT / "examples"
        config, _, body = parse((base / "vendors.md").read_text(encoding="utf-8"))
        self.assertEqual(set(config["walkthroughs"]), set(config["profiles"]))
        tables = body.split("## 제품별로 근거 한 가지 바꾸기")[1].split("## 직접 재현하기")[0].split("### ")[1:]
        self.assertEqual(len(tables), 4)
        for vendor, name in config["walkthroughs"].items():
            with self.subTest(vendor=vendor):
                section, = [s for s in tables if f"]({name})" in s]
                records = [line for line in section.splitlines() if line.startswith("|")][2:]
                self.assertEqual(len(records), 4)
                options = [[cell.strip() for cell in line.strip("|").split("|")] for line in records]
                self.assertEqual(len({opt[0] for opt in options}), 4)
                self.assertTrue(all(len(row) == 4 and all(row) for row in options))
                meta, _, lesson = parse((base / name).read_text(encoding="utf-8"))
                self.assertEqual(meta["group_id"], config["group_id"])
                self.assertEqual(meta["waf_vendor"], config["profiles"][vendor]["vendor"])
                if vendor in VENDORS:
                    for row in options:
                        self.assertIn("| " + " | ".join(row[1:]) + " |", lesson)
                if vendor == "MON":
                    self.assertEqual(config["profiles"][vendor]["report_pattern"], "736")
                    self.assertEqual([r[0] for r in options], ["736", "737", "738", "2248"])
