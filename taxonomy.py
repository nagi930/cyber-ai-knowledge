"""Structural validation. Semantic review belongs to the workflow."""
import re
import unicodedata
from pathlib import PurePosixPath

CORE = {"knowledge", "term", "dataset", "metric", "query"}
LEVELS = {"L1": "사실과 명세", "L2": "원리와 관계", "L3": "판단 기준", "L4": "업무 지침"}
AUX = ("references", "uses", "implements", "derived_from")
STATES = {"draft", "reviewed", "retired"}


def check(ok, message):
    if not ok:
        raise ValueError(message)


def strings(value, required=False):
    return (isinstance(value, list) and (value or not required)
            and all(isinstance(v, str) and v.strip() for v in value)
            and len(set(value)) == len(value))


def slug(value):
    return isinstance(value, str) and re.fullmatch(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*", value)


def valid(value, kind):
    if kind in ("list", "strings"):
        return strings(value, kind == "strings")
    if kind == "string":
        return isinstance(value, str) and value.strip() and value.isprintable()
    return type(value) is {"integer": int, "boolean": bool}.get(kind)


def validate_registry(types):
    check(CORE <= types.keys(), "missing core type")
    for key, spec in types.items():
        check(slug(key) and strings(spec["scopes"], True)
              and set(spec["scopes"]) <= {"shared", "hierarchy"}, "bad scope " + key)
        fields = spec["fields"]
        check(isinstance(fields, dict) and all(isinstance(k, str) and k.isidentifier()
              and v in {"string", "strings", "list", "integer", "boolean"}
              for k, v in fields.items()), "bad fields " + key)
        check(strings(spec.get("levels", [])) and set(spec.get("levels", [])) <= LEVELS.keys(),
              "bad levels " + key)
        check(strings(spec["unique_by"]) and all(k == "domain" or fields.get(k) in
              {"string", "integer", "boolean"} for k in spec["unique_by"]), "bad unique key " + key)


def asset_name(path, key):
    """Use spaces in reading names. Retain codes such as ISO 8601-1."""
    file = PurePosixPath(path)
    stem = file.stem
    words = stem.split(" ")
    check(file.name == unicodedata.normalize("NFC", file.name)
          and file.suffix == ".md" and re.search(r"[가-힣A-Za-z]", stem)
          and all(re.fullmatch(r"[가-힣A-Za-z0-9]+|[A-Za-z0-9]+(?:-[A-Za-z0-9]+)+[가-힣]*", w)
                  and ("-" not in w or re.search(r"\d", w)) for w in words)
          and key.casefold() not in (w.casefold() for w in words)
          and not any(a.casefold() == b.casefold() for a, b in zip(words, words[1:]))
          and not re.search(r"(?:^| )(?:draft|final|latest|최종본?|초안|v[0-9]+|"
                            r"\d{4}(?:-?\d{2}){2})(?: |$)", stem, re.I)
          and stem.casefold() not in {"readme", "index", "문서", "기타", "정리", "가이드"},
          "use a descriptive filename for " + key + ": " + file.name)


def validate_paths(rows):
    owners = {}
    for key, row in rows.items():
        asset_name(row["path"], key)
        old = row.get("legacy_paths", [])
        check(strings(old), "bad legacy_paths " + key)
        for path in [row["path"], *old]:
            p = PurePosixPath(path)
            parts = p.parts
            check(str(p) == path and path.isprintable() and "\\" not in path
                  and ".." not in parts and p.suffix == ".md" and len(parts) in (3, 4)
                  and parts[0] == row["domain"]
                  and ((len(parts) == 3 and parts[1] == "sources")
                       or (len(parts) == 4 and parts[1] in (*LEVELS, "shared") and slug(parts[2]))),
                  "invalid document path " + path)
            identity = unicodedata.normalize("NFC", path).casefold()
            check(owners.setdefault(identity, key) == key, "path collision " + path)
        check(row["path"] not in old, "current path in legacy_paths " + key)


def unique_map(rows, field):
    # Explicit decision and task bindings are local to a domain.
    result = {}
    for r in rows.values():
        if field not in r or r["status"] != "reviewed":
            continue
        pair = r["domain"], r[field]
        check(pair not in result, f"duplicate {field} {pair}")
        result[pair] = r["id"]
    return result


def edges(r, decisions):
    ids = list(r.get("basis", []))
    for decision in r.get("decisions", []):
        target = decisions.get((r["domain"], decision))
        if target and target not in ids:
            ids.append(target)
    return ids


def check_cycles(graph):
    seen, visiting = set(), set()

    def visit(key):
        if key in seen:
            return
        check(key not in visiting, "cycle at " + key)
        visiting.add(key)
        for k in graph[key]:
            visit(k)
        visiting.remove(key)
        seen.add(key)
    for k in graph:
        visit(k)


def validate(nodes, sources, types, tools):
    validate_registry(types)
    titles, keys = set(), set()
    check(not nodes.keys() & sources.keys(), "source ID collision")
    validate_paths({**nodes, **sources})
    for key, source in sources.items():
        evidence = source.get("evidence_kind", "unspecified")
        check(evidence in ("original", "excerpt", "summary", "locator", "unspecified"),
              "invalid evidence_kind " + key)
        if evidence in ("locator", "excerpt"):
            check(valid(source.get("locator"), "string"), "missing locator " + key)
    for key, r in nodes.items():
        domain, kind, level = r["domain"], r["type"], r.get("level")
        check(slug(domain) and r["status"] in STATES and r["id"] == key, "bad metadata " + key)
        check(kind in types, "unknown type " + key)
        spec = types[kind]
        check(spec.get("domain", domain) == domain, "different domain type " + key)
        check(r["content"].strip(), "empty content " + key)
        name = " ".join(unicodedata.normalize("NFC", r["title"]).casefold().split())
        check(name and not name.endswith(("?", "？")) and name != key.casefold()
              and not re.search(r"(?<!\S)(\w+)\s+\1(?!\S)", name), "unclear title " + key)
        if r["status"] != "retired":
            check((domain, name) not in titles, "duplicate title " + name)
            titles.add((domain, name))
        for field in ("aliases", "tags", "source_ids", "basis", "replaced_by", *AUX):
            check(strings(r.get(field, [])), "bad list " + key + " " + field)
        check(set(r.get("source_ids", [])) <= sources.keys(), "missing source " + key)
        check(all(sources[k]["domain"] == domain for k in r.get("source_ids", [])),
              "source outside domain " + key)
        check((r["status"] == "retired") == bool(r.get("replaced_by")), "replacement " + key)
        for k in r.get("replaced_by", []):
            check(k in nodes and nodes[k]["domain"] == domain and k != key, "bad replacement " + key)
        check(r.get("origin") in ("project", "public_summary", "synthesis", "proposed", "synthetic"),
              "origin " + key)
        if level is None:
            check("shared" in spec["scopes"] and not {"level", "task", "topic", "basis"} & r.keys(),
                  "invalid shared item " + key)
            folder = f"{domain}/shared/{kind}"
        else:
            check("hierarchy" in spec["scopes"] and level in LEVELS
                  and level in spec.get("levels", LEVELS) and slug(r["topic"]), "bad level " + key)
            folder = f"{domain}/{level}/{r['topic']}"
        check(str(PurePosixPath(r["path"]).parent) == folder, "wrong path " + key)
        if level == "L1" or r["origin"] == "public_summary":
            check(r.get("source_ids"), "source required " + key)
        if level in ("L2", "L3"):
            check(r.get("basis") or r.get("source_ids"), "grounding required " + key)
        for k in r.get("basis", []):
            b = nodes.get(k)
            check(b and b["domain"] == domain and b.get("level") and b["level"] <= level
                  and b["level"] != "L4", "invalid basis " + key + " -> " + k)
        check((level == "L3") == ("decision" in r), "decision role " + key)
        if level == "L3":
            check(slug(r["decision"]) and r.get("rule_kind") in ("policy", "evidence", "experience")
                  and strings(r.get("inputs"), True), "invalid decision " + key)
            for heading in ("판단 기준", "반례", "보류와 재검토"):
                check(re.search("^## " + heading + r"\s*\n(?!#)\S", r["content"], re.M),
                      "missing section " + key + " " + heading)
            if r["rule_kind"] == "policy" and r["status"] == "reviewed":
                check(r.get("authority") in r.get("source_ids", [])
                      and sources[r["authority"]].get("origin") == "policy",
                      "policy needs an explicit authority " + key)
        check((level == "L4") == ("task" in r), "task role " + key)
        if level == "L4":
            check(r.get("runner") == "scripts/run.py", "invalid task runner " + key)
            check(r["task"] == r["topic"] and strings(r.get("decisions"))
                  and all(slug(d) for d in r["decisions"]), "decision list " + key)
            check(strings(r.get("tools"), True) and set(r["tools"]) <= tools.keys()
                  and all(t in r["content"] for t in r["tools"]), "invalid tool contract " + key)
            check(r["decisions"] or r.get("basis") or any(r.get(f) for f in AUX),
                  "task needs an input " + key)
            check(all(nodes[k]["level"] != "L3" for k in r.get("basis", [])),
                  "bind L3 by decision " + key)
        else:
            check(not {"decisions", "tools", "runner"} & r.keys(), "unexpected task fields " + key)
        check(isinstance(r.get("claims", []), list), "claims " + key)
        for claim in r.get("claims", []):
            check(isinstance(claim, dict) and all(valid(claim.get(f), "string")
                  for f in ("subject", "property", "scope", "value"))
                  and strings(claim.get("source_ids"), True)
                  and set(claim["source_ids"]) <= set(r.get("source_ids", [])), "invalid claim " + key)
            # Aliases for an exact claim require a local, reviewable definition.
            aliases = claim.get("value_aliases", [])
            check(isinstance(aliases, list), "bad value_aliases " + key)
            seen_aliases = {claim["value"].strip().casefold()}
            for alias in aliases:
                check(isinstance(alias, dict) and set(alias) == {"value", "source_id", "quote"}
                      and all(valid(v, "string") for v in alias.values()), "bad alias " + key)
                sid, quote = alias["source_id"], alias["quote"]
                label = alias["value"].strip().casefold()
                check(label not in seen_aliases and sid in claim["source_ids"]
                      and sources[sid].get("evidence_kind") in ("original", "excerpt")
                      and quote in sources[sid]["content"] and alias["value"] in quote
                      and claim["value"] in quote, "check alias source " + key)
                seen_aliases.add(label)
        for field, data_type in spec["fields"].items():
            check(valid(r.get(field), data_type), "missing field " + key + " " + field)
        if spec["unique_by"] and r["status"] != "retired":
            identity = kind, *(r[f] for f in spec["unique_by"])
            check(identity not in keys, "duplicate type key " + key)
            keys.add(identity)
        for relation in AUX:
            for target in r.get(relation, []):
                other = nodes.get(target)
                check(other and "level" not in other and domain == other["domain"] and target != key,
                      "invalid reference " + key)
                if relation == "implements":
                    check(other["type"] == "metric", "not a metric " + key)
                if relation == "uses" and kind in ("metric", "query"):
                    check(other["type"] == "dataset", "not a dataset " + key)
        if kind == "dataset":
            check(set(r["keys"]) <= set(r["columns"]), "unknown key column " + key)
        if kind == "metric":
            check(any(r["time_field"] == nodes[k]["table"]+"."+col
                      for k in r["uses"] for col in nodes[k]["columns"]), "unknown time column " + key)
        if kind == "query":
            check(len(re.findall(r"^```sql\n(.+?)^```$", r["content"], re.M | re.S)) == 1
                  and all(set(nodes[t]["uses"]) <= set(r["uses"]) for t in r["implements"]),
                  "query inputs " + key)
    bindings = unique_map(nodes, "decision")
    unique_map(nodes, "task")
    check_cycles({k: edges(r, bindings) for k, r in nodes.items()})
    for rel in ("derived_from", "replaced_by"):
        check_cycles({k: r.get(rel, []) for k, r in nodes.items()})
