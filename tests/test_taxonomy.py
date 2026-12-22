"""Check the directory contract, tool boundaries and the public synthetic metric."""
from collections import Counter
from copy import deepcopy
import re
import sqlite3
import unittest

from knowledge import Knowledge, ROOT
from taxonomy import validate_path, validate_records


class TaxonomyTests(unittest.TestCase):
    def setUp(self):
        self.kb = Knowledge()

    def validate(self):
        kb = self.kb
        validate_records(kb.catalog["types"], kb.catalog["levels"], kb.nodes, kb.shared, kb.sources)

    def test_hierarchy_lookup_and_unique_titles(self):
        for task in self.kb.catalog["tasks"]:
            kb = Knowledge(task)
            hits = kb.call("search_knowledge", {"topic": "RSC"})["results"]
            self.assertGreater(len(hits), 1)
            for hit in hits:
                node = kb.read(hit["id"])
                self.assertEqual(hit["title"], node["title"])
                self.assertEqual(hit["topic_title"], "React2Shell")
                self.assertEqual(hit["path"].split("/")[:3], [hit["level"], "cybersecurity", "react2shell"])
                self.assertTrue((ROOT / hit["path"]).is_file())
            for node in kb.nodes.values():
                if node.get("entry_id"):
                    direct = kb.trace(node["id"])
                    parent = kb.trace(node["entry_id"], waf_vendor=node["waf_vendor"])
                    self.assertEqual(direct["entry_id"], parent["root"])
                    self.assertEqual({n["id"] for n in direct["nodes"]},
                                     {n["id"] for n in parent["nodes"]})

    def test_tags_and_legacy_filters(self):
        kb = self.kb
        for current, previous in [("waf-signature", "제품 규칙"), ("vulnerability-advisory", "취약점 공지")]:
            self.assertTrue(kb.search(kind=current)["results"])
            self.assertEqual(kb.search(kind=current), kb.search(kind=previous))
        self.assertEqual(kb.search(tag="반례"), kb.search(kind="반례"))
        self.assertEqual(kb.search(tag="반례", domain="finance")["results"], [])
        self.assertEqual(kb.search(scope="shared", level="L4")["results"], [])

    def test_workflows_cannot_be_reached_through_shared_data(self):
        kb = self.kb
        self.assertNotIn("shared", kb.prefetch(topic="RSC"))
        self.assertFalse(kb.search(kind="query", scope="hierarchy")["results"])
        query, = kb.search(kind="query", scope="shared")["results"]
        bundle = kb.prefetch(shared_id=query["id"])
        self.assertEqual(bundle["routes"], [])
        self.assertEqual(Counter(r["type"] for r in bundle["shared"]),
                         {"term": 1, "dataset": 2, "query": 1, "metric": 1})
        for row in bundle["shared"]:
            self.assertEqual(kb.call("read_knowledge", {"id": row["id"]}), row)
        with self.assertRaises(ValueError):
            kb.trace(query["id"])
        with self.assertRaises(ValueError):
            kb.prefetch(shared_id="RSC-11")
        with self.assertRaises(ValueError):
            kb.prefetch(shared_id=query["id"], topic="RSC")

    def test_bad_scope_link_or_unregistered_type(self):
        kb = self.kb
        for key, prop, value in [
            ("RSC-8", "references", ["RSC-11"]),
            ("RSC-7", "type", "undocumented"),
            ("RSC-10", "basis", ["RSC-10"]),
            ("RSC-8", "path", "L3/RSC-8.md"),
            ("RSC-F5-TRIAGE", "entry_id", "RSC-11"),
            ("F5-200204048", "signature", 200204048),
            ("RSC-8", "domain", "finance"),
        ]:
            with self.subTest(key=key, field=prop):
                original = kb.nodes[key]
                kb.nodes[key] = {**original, prop: value}
                with self.assertRaises(ValueError):
                    self.validate()
                kb.nodes[key] = original

    def test_registry_extension_and_uniqueness(self):
        kb = self.kb
        kb.catalog["types"]["asset-class"] = {
            "scopes": ["shared"], "domain": "cybersecurity",
            "fields": {"code": "string", "description": "string"}, "unique_by": ["domain", "code"]}
        record = dict(id="EXAMPLE", type="asset-class", domain="cybersecurity", origin="proposed",
                      title="Asset class example", content="Asset class", path="shared/cybersecurity/asset-class/asset-example.md",
                      description="Synthetic asset class")
        kb.shared["EXAMPLE"] = record
        with self.assertRaisesRegex(ValueError, "code"):
            self.validate()
        record["code"] = "A"
        self.validate()
        kb.shared["SECOND"] = {**record, "id": "SECOND", "title": "Another asset class",
                               "path": "shared/cybersecurity/asset-class/second-example.md"}
        with self.assertRaisesRegex(ValueError, "duplicate type key"):
            self.validate()

    def test_dataset_metric_and_query_contracts(self):
        kb = self.kb
        for key, prop, value in [
            ("DATA-WAF-REQUEST", "keys", ["missing_key"]),
            ("DATA-WAF-REQUEST", "derived_from", ["DATA-WAF-REQUEST"]),
            ("METRIC-RSC-BLOCKED", "time_field", "waf_request.missing"),
            ("QUERY-RSC-BLOCKED", "implements", ["TERM-WAF-BLOCK"]),
            ("QUERY-RSC-BLOCKED", "uses", ["DATA-WAF-REQUEST"]),
            ("TERM-WAF-BLOCK", "level", "L3"),
        ]:
            original = kb.shared[key]
            kb.shared[key] = {**original, prop: value}
            with self.subTest(key=key, field=prop), self.assertRaises(ValueError):
                self.validate()
            kb.shared[key] = original

    def test_same_signature_in_two_product_groups(self):
        kb = self.kb
        rule = deepcopy(kb.lookup_rule("F5", "200204048")["rule"])
        rule["group"] = "Fixture"
        kb.rules[("f5", rule["signature"], rule["group"])] = rule
        match = kb.lookup_rule("F5", rule["signature"])
        self.assertEqual(match["status"], "candidate")
        self.assertEqual(len(match["candidates"]), 2)
        self.assertNotIn("rule", match)
        self.assertEqual(kb.lookup_rule("F5", rule["signature"], "Fixture")["rule"], rule)

    def test_topic_folders_and_task_names(self):
        kb = self.kb
        self.assertEqual({k: v["folder"] for k, v in kb.catalog["tasks"].items()},
                         {"triage": "alert-triage", "evaluate": "analysis-review", "select": "case-selection"})
        for topic, config in kb.topics.items():
            self.assertEqual(kb.search(topic=config["folder"]), kb.search(topic=topic))
            self.assertEqual(kb.search(query=config["folder"]), kb.search(query=topic))
        for code, field, value in [
            ("RSC-7", "topic_folder", "ssrf"), ("RSC-7", "topic_folder", "../RSC"),
            ("RSC-8", "topic_folder", "react2shell"),
            ("RSC-10", "path", "L4/cybersecurity/react2shell/analysis-review/요청-확인.md"),
            ("RSC-8", "path", "L3/cybersecurity/RSC/판단-기준.md"),
        ]:
            original = kb.nodes[code]
            with self.subTest(code=code, value=value), self.assertRaises(ValueError):
                kb.nodes[code] = {**original, field: value}
                self.validate()
            kb.nodes[code] = original

    def test_titles_are_distinct_and_readable(self):
        kb = self.kb
        original = kb.nodes["RSC-8"]
        for title in ("RSC-8", "   ", "차단 사유인가?", "탐지 탐지 기준",
                      kb.nodes["RSC-7"]["title"].upper()):
            with self.subTest(title=title), self.assertRaises(ValueError):
                kb.nodes["RSC-8"] = {**original, "title": title}
                self.validate()
        kb.nodes["RSC-8"] = original
        self.validate()

    def test_filename_rules(self):
        folder = "L3/cybersecurity/react2shell"
        validate_path(folder + "/f5-시그니처-차단-사유-판정.md", folder, "RSC-8")
        for filename in ("rsc-8.md", "RSC-8.md", "조건.md", "요청-판정-최종.md",
                         "시그니처-검증-v2.md", "경로--대조.md", "로그 비교.md", "규칙-탐지-탐지.md"):
            with self.subTest(filename=filename), self.assertRaises(ValueError):
                validate_path(folder + "/" + filename, folder, "RSC-8")


class BlockMetricTests(unittest.TestCase):
    def test_query_on_synthetic_rows(self):
        kb = Knowledge()
        item = kb.read("QUERY-RSC-BLOCKED")
        sql = re.search(r"^```sql\n(.*?)^```$", item["content"], re.S | re.M)[1]
        db = sqlite3.connect(":memory:")
        self.addCleanup(db.close)
        db.executescript("""
            CREATE TABLE waf_request(request_key TEXT PRIMARY KEY, event_utc TEXT,
                                     final_action TEXT, causes_complete INTEGER);
            CREATE TABLE rule_match(request_key TEXT, rule_id TEXT, is_rsc INTEGER,
                                    is_cause INTEGER, PRIMARY KEY(request_key,rule_id));
        """)
        for data_id in item["uses"]:
            data = kb.read(data_id)
            columns = list(db.execute("SELECT name, pk FROM pragma_table_info(?)", (data["table"],)))
            self.assertEqual([name for name, _ in columns], data["columns"])
            self.assertEqual([name for name, pk in columns if pk], data["keys"])
        start, end = "2026-01-01T00:00:00Z", "2026-01-02T00:00:00Z"
        args = {"start_utc": start, "end_utc": end}
        self.assertEqual(set(args), set(item["parameters"]))
        db.executemany("INSERT INTO waf_request VALUES(?,?,?,?)", [
            (k, start if k != "F" else end, "ALLOW" if k == "D" else "BLOCK", int(k != "C"))
            for k in "ABCDEF"])
        db.executemany("INSERT INTO rule_match VALUES(?,?,?,?)", [
            ("A", "t1", 1, 0), ("A", "t2", 1, 0), ("A", "u1", 0, 1),
            ("B", "t1", 1, 1), ("C", "t1", 1, None), ("D", "t2", 1, 0),
            ("E", "u1", 0, 1), ("F", "t1", 1, 1)])
        db.commit()
        for change, expected in [
            ("", (3, 1, 1, 1)),
            ("INSERT INTO rule_match VALUES('B','t2',1,1)", (3, 1, 1, 1)),
            ("UPDATE rule_match SET is_cause=NULL WHERE request_key='B'", (3, 0, 1, 2)),
            ("UPDATE waf_request SET final_action='ALLOW' WHERE request_key='B'", (2, 0, 1, 1)),
            ("UPDATE waf_request SET causes_complete=0 WHERE request_key='A'", (3, 1, 0, 2)),
            ("UPDATE rule_match SET is_rsc=NULL WHERE rule_id='u1'", (3, 1, 0, 2)),
            ("UPDATE waf_request SET final_action='ALLOW'", (0, 0, 0, 0)),
            ("UPDATE rule_match SET is_cause=1 WHERE request_key='A' AND rule_id='t1'", (3, 2, 0, 1)),
        ]:
            with self.subTest(change=change):
                if change:
                    db.execute(change)
                db.execute("PRAGMA query_only = ON")
                cursor = db.execute(sql, args)
                self.assertEqual([col[0] for col in cursor.description], item["outputs"])
                self.assertEqual(cursor.fetchall(), [expected])
                db.execute("PRAGMA query_only = OFF")
                db.rollback()
