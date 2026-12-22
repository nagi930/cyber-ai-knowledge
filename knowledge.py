"""Read-only knowledge tools for an agent or a local analysis worker. Python 3.10+."""
import argparse
import copy
import json
import re
from pathlib import Path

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


def rule_key(vendor, signature):
    return vendor.strip().casefold(), signature.strip()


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
        self.prompt = (ROOT / self.config["prompt"]).read_text(encoding="utf-8").strip()
        specs = index(load("L4/tools.json"), "name")
        self.tools = {name: specs[name] for name in self.config["tools"]}
        self.handlers = {"lookup_rule": self.lookup_rule, "search_knowledge": self.search,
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
        ledger = load("L1/sources.json")
        self.checked_on = ledger["checked_on"]
        self.sources = index(ledger["sources"])
        self.rules = {}
        for rule in load("L1/rules.json"):
            key = rule_key(rule["waf_vendor"], rule["signature"])
            require(key not in self.rules, "duplicate vendor and signature")
            self.rules[key] = rule
        self.entries = index([n for n in self.nodes.values() if n["level"] == "L4"], "topic")
        self.validate()

    def validate(self):
        require(self.prompt and self.entries.keys() == self.topics.keys(), "missing task entry")
        for name in self.tools:
            require(name in self.prompt, "tool missing from prompt")
        for row in self.rules.values():
            n = self.read(row["fact"])
            require(n["level"] == "L1" and row["signature"] in n["content"], "bad rule link")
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
        rule = self.rules.get(rule_key(waf_vendor, signature))
        if not rule:
            return {"status": "unmatched"}
        if group is not None and group.strip() != rule["group"]:
            return {"status": "group_mismatch"}
        topic = self.read(rule["fact"])["topic"]
        return {"status": "matched" if group else "candidate", "rule": rule, **self._entry(topic)}

    def search(self, query="", topic=None, level=None, kind=None):
        if not any((query, topic, level, kind)):
            return {"topics": [self._entry(t) for t in self.topics]}
        q = query.strip().casefold()
        topics = set()
        for key, row in self.topics.items():
            values = [key, row["title"], *row["aliases"]]
            if q in {v.casefold() for v in values}:
                topics.add(key)
        for (_, sig), rule in self.rules.items():
            if sig.casefold() == q:
                topics.add(self.read(rule["fact"])["topic"])
        # Exact identifiers must not return a longer CVE or CWE by prefix.
        identifier = re.fullmatch(r"(?:cve-\d{4}-\d+|cwe-\d+)", q)
        results = []
        for row in self.nodes.values():
            if ((topic and row["topic"] != topic) or (level and row["level"] != level)
                    or (kind and row["type"] != kind)):
                continue
            if q and row["topic"] not in topics and q != row["id"].casefold():
                text = (row["type"] + " " + row["content"]).casefold()
                if identifier or not all(word in text for word in q.split()):
                    continue
            results.append({"id": row["id"], "level": row["level"], "type": row["type"],
                            **self._entry(row["topic"])})
        return {"results": results}

    def read(self, id):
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

    def trace(self, id):
        nodes, active, sources = {}, set(), {}

        def visit(key):
            require(key not in active, "cyclic knowledge reference")
            if key in nodes:
                return
            active.add(key)
            row = self.read(key)
            nodes[key] = row
            for sid in row["source_ids"]:
                for record in self.source(sid)["records"]:
                    sources[record["id"]] = None
            for target in row["basis"]:
                visit(target)
            active.remove(key)

        visit(id)
        return {"root": id, "nodes": list(nodes.values()), "source_ids": list(sources)}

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

    def prefetch(self, *, waf_vendor=None, signature=None, group=None, query=None, topic=None):
        """Return public context only. The host keeps the event and user data separately."""
        require(bool(waf_vendor) == bool(signature) and (not group or signature),
                "supply both vendor and signature")
        result = {**self.start(), "tools": [], "routes": [], "sources": []}
        topics = []
        if signature:
            args = {"waf_vendor": waf_vendor, "signature": signature}
            if group is not None:
                args["group"] = group
            match = self.call("lookup_rule", args)
            result["rule_lookup"] = match
            if "topic" in match:
                topics.append(match["topic"])
        if query is not None or topic is not None:
            args = {k: v for k, v in (("query", query), ("topic", topic)) if v is not None}
            hits = self.call("search_knowledge", args)
            topics.extend(hit["topic"] for hit in hits["results"])
        topics = list(dict.fromkeys(topics))
        if len(topics) != 1:
            result["retrieval"] = "ambiguous" if topics else "no_match"
            result["choices"] = [self._entry(t) for t in topics]
            return result
        topic = topics[0]
        trace = self.call("trace_basis", {"id": self.entries[topic]["id"]})
        result["routes"].append(trace)
        result["retrieval"] = "context_found"
        sources = {}
        for sid in trace["source_ids"]:
            for record in self.call("read_source", {"id": sid})["records"]:
                sources[record["id"]] = record
        result["sources"] = list(sources.values())
        result["checked_on"] = self.checked_on
        if "read_example_pair" in self.tools:
            result["example"] = self.call("read_example_pair", {"topic": topic})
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
                    "sources": len(kb.sources), "rules": len(kb.rules)}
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
