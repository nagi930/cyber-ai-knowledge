"""Read-only knowledge tools for an agent or a local analysis worker. Python 3.10+."""
import argparse
import copy
import json
import re
from pathlib import Path

from taxonomy import LINKS, TASK_FOLDERS, topic_folders, validate_records

ROOT = Path(__file__).resolve().parent
FILES = {"L1": "L1/facts.json", "L2": "L2/mechanisms.json",
         "L3": "L3/criteria.json", "L4": "L4/procedures.json"}


def load(path):
    def no_duplicate_keys(pairs):
        data = dict(pairs)
        if len(pairs) != len(data):
            raise ValueError("duplicate JSON field")
        return data

    return json.loads((ROOT / path).read_text(encoding="utf-8"),
                      object_pairs_hook=no_duplicate_keys)


def index(rows, key="id"):
    data = {row[key]: row for row in rows}
    if len(data) != len(rows):
        raise ValueError("duplicate identifier")
    return data


def require(condition, message):
    if not condition:
        raise ValueError(message)


def rule_key(vendor, signature, group):
    return vendor.strip().casefold(), signature.strip(), group.strip()


def kind_matches(row, kind):
    if not kind or kind == row["type"] or kind in row.get("tags", []):
        return True
    # Old Korean filters remain available without repeating workflow metadata.
    if row.get("task"):
        label = {"triage": "관제 절차", "evaluate": "평가 기준", "select": "학습 사례 선정"}
        return kind == ("제품 " if row.get("waf_vendor") else "") + label[row["task"]]
    return kind == {"waf-signature": "제품 규칙",
                    "vulnerability-advisory": "취약점 공지"}.get(row["type"])


def check_args(schema, args):
    props = schema["properties"]
    require(isinstance(args, dict) and set(schema["required"]) <= args.keys() <= props.keys(),
            "invalid arguments")
    for key, value in args.items():
        spec = props[key]
        require(isinstance(value, str) and spec["minLength"] <= len(value) <= spec["maxLength"]
                and value.strip() and value.isprintable()
                and ("enum" not in spec or value in spec["enum"]), "invalid argument value")


class Knowledge:
    def __init__(self, task="triage"):
        self.catalog = load("catalog.json")
        require(task in self.catalog["tasks"], "unknown task")
        self.task = task
        self.topics = self.catalog["topics"]
        self.config = self.catalog["tasks"][task]
        prompt = (ROOT / self.config["prompt"]).read_text(encoding="utf-8")
        require(prompt.startswith("---\n") and "\n---\n" in prompt, "missing prompt frontmatter")
        self.prompt = prompt.split("\n---\n", 1)[1].strip()
        specs = index(load("L4/tools.json"), "name")
        self.tools = {name: specs[name] for name in self.config["tools"]}
        self.handlers = {"explore_catalog": self.explore, "lookup_rule": self.lookup_rule,
                         "search_knowledge": self.search,
                         "read_knowledge": self.read, "trace_basis": self.trace,
                         "read_source": self.source}
        self.pairs = {}
        if task in {"evaluate", "select"}:
            self.pairs = index(load("examples/pairs.json"), "topic")
            self.handlers["read_example_pair"] = self.pair
        require(set(self.handlers) == set(self.tools), "tool allowlist mismatch")
        self.nodes = {}
        for level, path in FILES.items():
            for node in load(path):
                require(node["level"] == level, "wrong level")
                if level == "L4" and node["task"] != task:
                    continue
                require(node["id"] not in self.nodes, "duplicate knowledge ID")
                self.nodes[node["id"]] = node
        self.shared = index(load("shared/catalog.json"))
        ledger = load("L1/sources.json")
        self.checked_on = ledger["checked_on"]
        self.sources = index(ledger["sources"])
        self.cves = index([r for r in self.nodes.values() if r["type"] == "vulnerability-advisory"], "cve")
        self.rules = {}
        for rule in load("L1/rules.json"):
            key = rule_key(rule["waf_vendor"], rule["signature"], rule["group"])
            require(key not in self.rules, "duplicate vendor and signature")
            self.rules[key] = rule
        self.entries = index([n for n in self.nodes.values() if n["level"] == "L4"
                              and not n.get("waf_vendor")], "topic")
        self.validate()

    def validate(self):
        require(self.prompt and self.entries.keys() == self.topics.keys(), "missing task entry")
        for name in self.tools:
            require(name in self.prompt, "tool missing from prompt")
        validate_records(self.catalog["types"], self.catalog["levels"], self.nodes,
                         self.shared, self.sources)
        require(self.config.get("folder") == TASK_FOLDERS[self.task], "task folder mismatch")
        require({k: (v["domain"], v["folder"]) for k, v in self.topics.items()} ==
                topic_folders(self.nodes), "topic folder mismatch")
        for row in self.rules.values():
            n = self.read(row["fact"])
            require(n["level"] == "L1" and n["type"] == "waf-signature" and
                    all(n[k] == v for k, v in row.items() if k != "fact"), "bad rule link")
            for cve in row["cves"]:
                require(cve in self.cves and n["topic"] == self.cves[cve]["topic"], "bad rule CVE")
        for source in self.sources.values():
            require(source["url"].startswith("https://") and source["note"], "bad source")
            self.source(source["id"])
        for node in self.nodes.values():
            level = node["level"]
            require(node["topic"] in self.topics and node["content"].strip(), "missing topic or text")
            require(node["type"] in self.catalog["levels"][level]["types"], "unknown type")
            require(all(i in self.sources for i in node["source_ids"]), "unknown source")
            if level in ("L1", "L2"):
                require(node["source_ids"] and node["origin"] == "public_summary", "unattributed fact")
            else:
                require(node["basis"] and node["origin"] == "proposed", "unattributed proposal")
            for parent in node["basis"]:
                target = self.read(parent)
                require(target["topic"] == node["topic"] and target["level"] <= level,
                        "unexpected dependency")
            path = self.trace(node["id"])
            if level == "L4":
                require({r["level"] for r in path["nodes"]} == set(FILES), "incomplete route")
        if self.task != "triage":
            require(self.pairs.keys() == self.topics.keys(), "missing example")
            for pair in self.pairs.values():
                require(pair["synthetic"] is True and len(set(pair["variants"])) == 2,
                        "invalid synthetic pair")

    def _entry(self, topic):
        return {"topic": topic, "title": self.topics[topic]["title"],
                "entry_id": self.entries[topic]["id"]}

    def lookup_rule(self, waf_vendor, signature, group=None):
        vendor = waf_vendor.strip().casefold()
        options = [r for (v, sig, _), r in self.rules.items()
                   if vendor == v and sig == signature.strip()]
        if not options:
            return {"status": "unmatched"}
        if group is not None:
            rule = self.rules.get(rule_key(waf_vendor, signature, group))
            if rule is None:
                return {"status": "group_mismatch"}
        elif len(options) > 1:
            return {"status": "candidate", "candidates": options}
        else:
            rule = options[0]
        topic = self.read(rule["fact"])["topic"]
        return {"status": "matched" if group else "candidate", "rule": rule, **self._entry(topic)}

    def explore(self, topic=None, cve=None, waf_vendor=None):
        """Use documented associations only. Co-occurrence in a topic is not a CVE mapping."""
        vendor = waf_vendor.strip().casefold() if waf_vendor else None
        cve = cve.strip().upper() if cve else None
        topic = topic.strip().upper() if topic else None
        if not (topic or cve or vendor):
            return {"topics": [self._entry(t) for t in self.topics],
                    "cves": sorted(self.cves),
                    "vendors": sorted({r["waf_vendor"] for r in self.nodes.values()
                                       if r["level"] == "L1" and r.get("waf_vendor")})}

        def matches(row):
            return ((not topic or row["topic"] == topic) and
                    (not vendor or row.get("waf_vendor", "").casefold() == vendor))

        rules, references, related, topics = [], [], set(), set()
        for rule in self.rules.values():
            node = self.read(rule["fact"])
            if not matches(node) or (cve and cve not in rule["cves"]):
                continue
            rules.append({**rule, "path": node["path"], **self._entry(node["topic"])})
            related.update(rule["cves"])
            topics.add(node["topic"])
        for row in self.nodes.values():
            if row["level"] != "L1" or not row.get("waf_vendor") or row.get("signature"):
                continue
            if not matches(row) or (cve and cve not in row.get("mentions", [])):
                continue
            fields = ("id", "title", "path", "waf_vendor", "topic", "type", "pattern_id", "pattern_scope")
            references.append({k: row[k] for k in fields if k in row})
            related.update(row.get("mentions", []))
            topics.add(row["topic"])
        advisories = []
        for key, row in self.cves.items():
            if (topic and topic != row["topic"]) or (cve and key != cve) or (vendor and key not in related):
                continue
            advisories.append({k: row[k] for k in ("id", "cve", "product", "topic", "path")})
            topics.add(row["topic"])
        return {"topics": [self._entry(t) for t in sorted(topics)], "advisories": advisories,
                "rules": rules, "references": references}

    def search(self, query="", topic=None, level=None, kind=None, domain=None,
               tag=None, scope=None):
        if not any((query, topic, level, kind, domain, tag, scope)):
            return {"topics": [self._entry(t) for t in self.topics]}
        q = query.strip().casefold()
        topics = set()
        for key, row in self.topics.items():
            values = [key, row["title"], row["folder"], *row["aliases"]]
            if q in {v.casefold() for v in values}:
                topics.add(key)
        cve = self.cves.get(q.upper())
        if cve:
            topics.add(cve["topic"])
        for (_, sig, _), rule in self.rules.items():
            if sig.casefold() == q:
                topics.add(self.read(rule["fact"])["topic"])
        if topic:
            raw = topic.strip().casefold()
            topic = next((k for k, t in self.topics.items() if raw == t["folder"]), raw.upper())
        vendor_query = False
        for row in self.nodes.values():
            if q and row.get("waf_vendor", "").casefold() == q:
                vendor_query = True
                topics.add(row["topic"])
        # Exact identifiers must not return a longer CVE or CWE by prefix.
        identifier = re.fullmatch(r"(?:cve-\d{4}-\d+|cwe-\d+)", q)
        results = []
        # Existing topic lookups and prefetch must never receive unscoped resources.
        if not level and not topic and (scope == "shared" or (not scope and kind)):
            for key, row in self.shared.items():
                if ((domain and row["domain"] != domain) or not kind_matches(row, kind)
                        or (tag and tag not in row.get("tags", []))):
                    continue
                text = " ".join([key, row["title"], row["content"], *row.get("aliases", []),
                                 *row.get("tags", [])]).casefold()
                if q and q != key.casefold() and (identifier or not all(w in text for w in q.split())):
                    continue
                results.append({**{k: row[k] for k in ("id", "type", "title", "path", "domain")},
                                "scope": "shared"})
        if scope == "shared":
            return {"results": results}
        for row in self.nodes.values():
            if ((topic and row["topic"] != topic) or (level and row["level"] != level)
                    or not kind_matches(row, kind) or (domain and row["domain"] != domain)
                    or (tag and tag not in row.get("tags", []))):
                continue
            if vendor_query and row.get("waf_vendor") and row["waf_vendor"].casefold() != q:
                continue
            # A topic-level lookup has one entry point. Product procedures are
            # reachable via trace_basis, exact IDs, vendor names, and kind filters.
            if (level == "L4" and row.get("waf_vendor") and not kind and
                    q not in (row["id"].casefold(), row["waf_vendor"].casefold())):
                continue
            if cve and row["level"] == "L1":
                if q.upper() not in [row.get("cve"), *row.get("cves", []), *row.get("mentions", [])]:
                    continue
            if q and row["topic"] not in topics and q != row["id"].casefold():
                text = " ".join([row["type"], row["title"], row["content"], row.get("signature", ""),
                                 *row.get("tags", [])]).casefold()
                if identifier or topics or not all(word in text for word in q.split()):
                    continue
            entry = self._entry(row["topic"])
            results.append({"id": row["id"], "level": row["level"], "type": row["type"],
                            "path": row["path"], "title": row["title"], "domain": row["domain"],
                            "topic": row["topic"], "topic_title": entry["title"],
                            "entry_id": entry["entry_id"], "scope": "hierarchy"})
        return {"results": results}

    def read(self, id):
        if id in self.shared:
            return self.shared[id]
        require(id in self.nodes, "unknown or inaccessible knowledge ID")
        return self.nodes[id]

    def source(self, id):
        records = []
        seen = set()
        while id:
            require(id in self.sources and id not in seen, "missing source or cyclic correction")
            seen.add(id)
            source = self.sources[id]
            records.append(source)
            id = source.get("superseded_by")
        return {"checked_on": self.checked_on, "records": records}

    def trace(self, id, rule_id=None, cve=None, waf_vendor=None):
        nodes, active, sources = {}, set(), {}
        require(id in self.nodes and (not rule_id or rule_id in self.nodes),
                "trace_basis requires a scoped knowledge ID")
        root = self.read(id)
        selected = self.read(rule_id) if rule_id else None
        vendor = waf_vendor.strip().casefold() if waf_vendor else None
        if not vendor and root["level"] in ("L2", "L3", "L4") and root.get("waf_vendor"):
            vendor = root["waf_vendor"].casefold()
        related = None
        if vendor:
            coverage = self.explore(topic=root["topic"], cve=cve, waf_vendor=vendor)
            require(coverage["topics"], "vendor scope not available")
            related = {r["cve"] for r in coverage["advisories"]}
        if selected:
            require(selected.get("signature") and selected["topic"] == root["topic"], "bad rule scope")
        if cve:
            cve = cve.strip().upper()
            require(cve in self.cves and self.cves[cve]["topic"] == root["topic"], "bad CVE scope")
            require(not selected or cve in selected["cves"], "no direct rule mapping")

        def relevant(row):
            if vendor and row.get("waf_vendor") and row["waf_vendor"].casefold() != vendor:
                return False
            if selected and row.get("waf_vendor") and row["waf_vendor"] != selected["waf_vendor"]:
                return False
            if row.get("signature"):
                return (not selected or row["id"] == rule_id) and (not cve or cve in row["cves"])
            if row.get("cve"):
                if cve:
                    return row["cve"] == cve
                if related is not None and row["cve"] not in related:
                    return False
                return not selected or row["cve"] in selected["cves"]
            if row.get("mentions") and selected and not set(row["mentions"]).intersection(selected["cves"]):
                return False
            if row.get("mentions") and cve and cve not in row["mentions"]:
                return False
            return True

        def visit(key):
            require(key not in active, "cyclic knowledge reference")
            if key in nodes:
                return
            active.add(key)
            row = self.read(key)
            if not relevant(row):
                active.remove(key)
                return
            nodes[key] = row
            for sid in row["source_ids"]:
                for record in self.source(sid)["records"]:
                    sources[record["id"]] = None
            for target in row["basis"]:
                visit(target)
            active.remove(key)

        visit(id)
        # Include the common workflow in the same product scope. entry_id is
        # navigational, so it is never followed as a reverse evidence edge.
        if root.get("entry_id"):
            visit(root["entry_id"])
        require(id in nodes and (not selected or rule_id in nodes), "scope not reachable")
        if cve:
            require(self.cves[cve]["id"] in nodes, "CVE not reachable")
        visible = [{**row, "basis": [k for k in row["basis"] if k in nodes]} for row in nodes.values()]
        result = {"root": id, "nodes": visible, "source_ids": list(sources)}
        if root.get("entry_id"):
            result["entry_id"] = root["entry_id"]
        return result

    def pair(self, topic):
        require(topic in self.pairs, "unknown or inaccessible example")
        return self.pairs[topic]

    def call(self, name, arguments):
        require(name in self.tools, "tool unavailable")
        check_args(self.tools[name]["parameters"], arguments)
        return copy.deepcopy(self.handlers[name](**arguments))

    def start(self):
        return {"system": self.prompt, "task": self.task, "version": self.catalog["version"],
                "status": self.catalog["status"], "tools": copy.deepcopy(list(self.tools.values()))}

    def prefetch(self, *, waf_vendor=None, signature=None, group=None, query=None, topic=None,
                 cve=None, shared_id=None):
        """Return public context only. The host keeps the event and user data separately."""
        require((not signature or waf_vendor) and (not group or signature), "missing vendor or signature")
        result = {**self.start(), "tools": [], "routes": [], "sources": []}
        if shared_id is not None:
            require(not any((waf_vendor, signature, group, query, topic, cve)) and
                    isinstance(shared_id, str) and shared_id in self.shared, "bad shared scope")
            # Do not mix statistic definitions or SQL into an incident trace.
            items = {}

            def visit(key):
                if key not in items:
                    items[key] = self.call("read_knowledge", {"id": key})
                    for relation in LINKS:
                        for child in items[key].get(relation, []):
                            visit(child)
            visit(shared_id)
            sources = {}
            for item in items.values():
                for sid in item.get("source_ids", []):
                    for record in self.source(sid)["records"]:
                        sources[record["id"]] = record
            return {**result, "retrieval": "shared_found", "shared": list(items.values()),
                    "sources": list(sources.values())}
        topics = []
        match = {}
        require(all(arg is None or (isinstance(arg, str) and arg.strip() and arg.isprintable())
                    for arg in (query, topic, cve, signature, waf_vendor, group)), "invalid filters")
        if topic:
            topic = topic.strip().upper()
        if query and query.strip().upper().startswith("CVE-"):
            require(not cve or cve.strip().upper() == query.strip().upper(), "conflicting CVEs")
            cve, query = query, None
        if signature:
            args = {"waf_vendor": waf_vendor, "signature": signature}
            if group is not None:
                args["group"] = group
            match = self.call("lookup_rule", args)
            result["rule_lookup"] = match
            if "topic" in match:
                topics.append(match["topic"])
            elif match["status"] == "unmatched":
                # Some products emit the public topic title in place of a rule.
                # Never promote this fallback to a rule or use arbitrary event text.
                titles = [key for key, row in self.topics.items()
                          if signature.strip().casefold() == row["title"].casefold()]
                if len(titles) == 1:
                    clue = titles[0]
                    advisory = self.cves.get(cve.strip().upper()) if cve else None
                    if (topic and topic != clue) or (advisory and advisory["topic"] != clue):
                        result["retrieval"] = "unverified_mapping"
                        return result
                    topic = clue
        # A failed signature lookup still constrains every fallback to the supplied
        # vendor. Do not turn an unknown signature alone into a vendor-wide search.
        vendor_scope = waf_vendor if "rule" not in match else None
        if cve or (vendor_scope and (not signature or topic or query)):
            args = {k: v for k, v in (("waf_vendor", vendor_scope),
                                       ("topic", topic), ("cve", cve)) if v is not None}
            coverage = self.call("explore_catalog", args)
            if not coverage["topics"]:
                result["retrieval"] = "no_match"
                result["choices"] = []
                return result
            topics.extend(item["topic"] for item in coverage["topics"])
            if "rule" in match and cve and cve.strip().upper() not in match["rule"]["cves"]:
                result["retrieval"] = "unverified_mapping"
                return result
        if query is not None or (topic is not None and not cve and not vendor_scope):
            args = {k: v for k, v in (("query", query), ("topic", topic)) if v is not None}
            hits = self.call("search_knowledge", args)
            found = {hit["topic"] for hit in hits["results"] if hit.get("topic")}
            if topics and vendor_scope:
                topics = [t for t in topics if t in found]
            else:
                topics.extend(sorted(found))
        topics = list(dict.fromkeys(topics))
        if len(topics) != 1 or (vendor_scope and not any((query, signature, cve, topic))):
            result["retrieval"] = "ambiguous" if topics else "no_match"
            result["choices"] = [self._entry(t) for t in topics]
            return result
        topic = topics[0]
        scope = {"id": self.entries[topic]["id"]}
        if "rule" in match:
            scope["rule_id"] = match["rule"]["fact"]
        elif vendor_scope:
            scope["waf_vendor"] = vendor_scope
        if cve:
            scope["cve"] = cve
        trace = self.call("trace_basis", scope)
        result["routes"].append(trace)
        result["retrieval"] = "context_found"
        sources = {}
        for sid in trace["source_ids"]:
            for record in self.call("read_source", {"id": sid})["records"]:
                sources[record["id"]] = record
        result["sources"] = list(sources.values())
        result["checked_on"] = self.checked_on
        if "read_example_pair" in self.tools:
            pair = self.call("read_example_pair", {"topic": topic})
            example_vendor = pair["fixed"].get("vendor")
            if (not waf_vendor or not example_vendor or
                    example_vendor.casefold() == waf_vendor.strip().casefold()):
                result["example"] = pair
        return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["start", "call", "prefetch", "check"])
    parser.add_argument("args", nargs="*")
    parser.add_argument("--task", default="triage", choices=["triage", "evaluate", "select"])
    ns = parser.parse_args()
    try:
        kb = Knowledge(ns.task)
        if ns.mode == "check" and not ns.args:
            data = {"tasks": {t: len(Knowledge(t).nodes) for t in kb.catalog["tasks"]},
                    "shared": len(kb.shared), "types": len(kb.catalog["types"]),
                    "sources": len(kb.sources), "rules": len(kb.rules),
                    "cves": len(kb.cves), "topics": len(kb.topics)}
        elif ns.mode == "start" and not ns.args:
            data = kb.start()
        elif ns.mode == "call" and len(ns.args) == 2:
            data = kb.call(ns.args[0], json.loads(ns.args[1]))
        elif ns.mode == "prefetch" and len(ns.args) == 1:
            args = json.loads(ns.args[0])
            require(isinstance(args, dict), "object required")
            data = kb.prefetch(**args)
        else:
            parser.error("expected start | check | call NAME JSON | prefetch JSON")
    except (ValueError, KeyError, TypeError, OSError):
        parser.error("check task access, arguments, identifiers and local knowledge files")
    print(json.dumps(data, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
