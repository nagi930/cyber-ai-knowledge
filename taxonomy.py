"""Validate the Markdown-defined registry at build time and in the offline reader."""
import re
import unicodedata
from pathlib import PurePosixPath


LINKS = ("references", "uses", "implements", "derived_from")
CORE = {"knowledge", "term", "metric", "dataset", "query"}
TASK_FOLDERS = {"triage": "alert-triage", "evaluate": "analysis-review", "select": "case-selection"}
FIELDS = {"string", "strings", "list", "integer", "boolean"}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def strings(items):
    return (isinstance(items, list) and all(isinstance(v, str) and v.strip() for v in items)
            and len(set(items)) == len(items))


def validate_registry(types, levels):
    check(CORE <= types.keys(), "missing core type")
    check(set(levels) == {"L1", "L2", "L3", "L4"}, "invalid hierarchy")
    for level, spec in levels.items():
        source = level in ("L1", "L2")
        check(spec["origin"] == ("public_summary" if source else "proposed") and
              spec["required_links"] == ("source_ids" if source else "basis"), "level policy " + level)
    for key, spec in types.items():
        check(re.fullmatch("[a-z][a-z0-9-]{0,35}", key), "bad type key " + key)
        check(strings(spec["scopes"]) and spec["scopes"] and
              set(spec["scopes"]) <= {"shared", "hierarchy"}, "bad scopes " + key)
        check(strings(spec.get("levels", [])) and set(spec.get("levels", [])) <= levels.keys(),
              "invalid levels " + key)
        fields = spec["fields"]
        check(isinstance(fields, dict) and all(isinstance(k, str) and k.isidentifier() and
              v in FIELDS for k, v in fields.items()), "bad field schema " + key)
        check(strings(spec["unique_by"]) and all(k == "domain" or fields.get(k) in
              ("string", "integer", "boolean") for k in spec["unique_by"]), "bad unique key " + key)


def topic_folders(nodes):
    """Only the shared L2 principle names a topic folder for all four levels."""
    registered, used = {}, set()
    for key, row in nodes.items():
        if row.get("level") != "L2" or "attack" not in row or row.get("waf_vendor"):
            check("topic_folder" not in row, "unexpected topic folder " + key)
            continue
        folder, topic = row.get("topic_folder"), row["topic"]
        check(isinstance(folder, str) and len(folder) <= 32 and re.fullmatch("[a-z][a-z0-9]*(?:-[a-z0-9]+)*", folder),
              "invalid topic folder " + key)
        identity = (row["domain"], folder)
        check(topic not in registered and identity not in used, "duplicate topic folder " + key)
        used.add(identity)
        registered[topic] = identity
    return registered


def validate_title(row, key, seen):
    title = row.get("title")
    check(isinstance(title, str) and title.strip() and title.isprintable(), "missing title " + key)
    label = " ".join(unicodedata.normalize("NFC", title).casefold().split())
    blocked = {key.casefold(), *(str(row.get(f, "")).casefold() for f in ("signature", "cve"))}
    check(label not in blocked and not label.endswith(("?", "？")) and
          not re.search(r"(?<!\S)(\w+)\s+\1(?!\S)", label), "unclear title " + key)
    pair = row["domain"], label
    check(pair not in seen, "duplicate title " + key + " / " + seen.get(pair, ""))
    seen[pair] = key


def validate_path(path, folder, key):
    """IDs stay stable across moves. A slug is for readers browsing one folder."""
    file = PurePosixPath(path)
    check(str(file.parent) == folder, "wrong knowledge path " + key)
    check(unicodedata.normalize("NFC", file.name) == file.name and
          re.fullmatch(r"[a-z0-9가-힣]+(?:-[a-z0-9가-힣]+)+\.md", file.name) and
          not re.search(r"(?:^|-)([^-]+)-\1(?:-|$)", file.stem) and
          file.stem != key.casefold() and not file.stem.replace("-", "").isdecimal() and
          not re.search(r"(?:^|-)(?:draft|final|latest|최종|초안|v[0-9]+)$", file.stem),
          "use a descriptive filename for " + key + ": " + file.name)


def validate_records(types, levels, nodes, shared, sources):
    """Shared edges are opt-in references, never evidence traversal or task shortcuts."""
    validate_registry(types, levels)
    check(not (nodes.keys() & shared.keys() or (nodes.keys() | shared.keys()) & sources.keys()),
          "ID collision")
    folders = topic_folders(nodes)
    seen_titles = {}
    unique = set()
    for key, row in {**nodes, **shared}.items():
        kind, domain = row["type"], row.get("domain")
        check(isinstance(key, str) and 0 < len(key) <= 48 and key.strip() == key and key.isprintable(),
              "invalid ID " + str(key))
        check(isinstance(domain, str) and re.fullmatch("[a-z][a-z0-9-]{0,47}", domain), "domain " + key)
        validate_title(row, key, seen_titles)
        check(kind in types, "unknown type " + key)
        spec = types[kind]
        scope = "shared" if key in shared else "hierarchy"
        check(scope in spec["scopes"] and spec.get("domain", domain) == domain, "wrong scope " + key)
        check(strings(row.get("tags", [])), "bad tags " + key)
        check(row["content"].strip(), "empty content " + key)
        if scope == "shared":
            check(not {"level", "basis", "task", "entry_id", "topic", "waf_vendor"} & row.keys()
                  and row["origin"] in {"proposed", "public_summary"}, "invalid shared item " + key)
            check(row["origin"] != "public_summary" or row.get("source_ids"), "missing source " + key)
            validate_path(row["path"], f"shared/{domain}/{kind}", key)
        else:
            level = row["level"]
            topic = row["topic"]
            check(topic in folders and folders[topic][0] == domain, "invalid topic " + key)
            root = f"{level}/{domain}/{folders[topic][1]}"
            if level == "L1":
                check(kind != "facts", "reserved folder name " + key)
                root += "/" + ("facts" if kind == "knowledge" else kind)
            elif level == "L4":
                check(row.get("task") in TASK_FOLDERS, "unknown task " + key)
                root += "/" + TASK_FOLDERS[row["task"]]
            validate_path(row["path"], root, key)
            check(level in spec.get("levels", levels), "type not valid for level " + key)
            check(row["origin"] == levels[level]["origin"] and row[levels[level]["required_links"]],
                  "missing evidence or wrong origin " + key)
            check((level == "L4") == ("task" in row), "wrong task scope " + key)
            for target in row["basis"]:
                base = nodes.get(target)
                check(base and base["domain"] == domain and row["topic"] == base["topic"] and
                      base["level"] <= level and base.get("task") in (None, row.get("task")),
                      "bad basis " + key + " -> " + target)
            if level == "L4" and row.get("waf_vendor"):
                entry = nodes.get(row.get("entry_id"))
                check(entry and entry.get("task") == row["task"] and not entry.get("waf_vendor") and
                      key in entry["basis"], "wrong task entry " + key)
            else:
                check("entry_id" not in row, "unexpected entry " + key)
        check(strings(row.get("source_ids", [])) and set(row.get("source_ids", [])) <= sources.keys(),
              "unknown source " + key)
        for field, data_type in spec["fields"].items():
            value = row.get(field)
            if data_type == "string":
                valid = isinstance(value, str) and value.strip()
            elif data_type in ("list", "strings"):
                valid = strings(value) and (data_type == "list" or value)
            else:
                valid = type(value) is {"integer": int, "boolean": bool}[data_type]
            check(valid, f"{key}: missing or invalid {field}")
        if spec["unique_by"]:
            identity = (kind, *(row[f] for f in spec["unique_by"]))
            check(identity not in unique, "duplicate type key " + key)
            unique.add(identity)
        for relation in LINKS:
            values = row.get(relation, [])
            check(strings(values), "invalid links " + key)
            for target in values:
                check(target != key and target in shared, f"{key}: invalid {relation} -> {target}")
                if relation == "implements":
                    check(shared[target]["type"] == "metric", "expected metric " + target)
                if relation == "uses" and kind in {"metric", "query"}:
                    check(shared[target]["type"] == "dataset", "expected dataset " + target)
        if kind == "dataset":
            check(set(row["keys"]) <= set(row["columns"]), "invalid dataset keys " + key)
        if kind == "metric":
            check(any(row["time_field"] == shared[t]["table"] + "." + c
                      for t in row["uses"] for c in shared[t]["columns"]), "unknown time field " + key)
        if kind == "query":
            blocks = re.findall(r"^```sql\n(.*?)^```$", row["content"], re.M | re.S)
            check(len(blocks) == 1 and blocks[0].strip(), "expected a single SQL block " + key)
            check(all(set(shared[t]["uses"]) <= set(row["uses"]) for t in row["implements"]),
                  "query misses metric inputs " + key)

    # Authoritative evidence and data lineage must not point back to themselves.
    for rows, field in ((nodes, "basis"), (shared, "derived_from")):
        done, active = set(), set()

        def visit(key):
            if key in done:
                return
            check(key not in active, "cycle in " + field + ": " + key)
            active.add(key)
            for target in rows[key].get(field, []):
                visit(target)
            active.remove(key)
            done.add(key)

        for key in rows:
            visit(key)
