"""Data-in, proposal-out tools. Only trusted code can publish repository changes."""
import difflib
import re
import unicodedata
from urllib.parse import unquote
from pathlib import Path, PurePosixPath

from taxonomy import check, strings, valid


def norm(s):
    return " ".join(unicodedata.normalize("NFC", s).casefold().split())


def compact(s):
    return re.sub(r"[\s-]+", "", norm(s))


def rank(row, query):
    """Return the current path even when the caller still has the old one."""
    q = norm(unquote(query))
    needle = compact(q)
    if not re.search(r"\w", needle):
        return 0
    names, paths = [], [row["path"], *row.get("legacy_paths", [])]
    for path in paths:
        p = PurePosixPath(path)
        names.extend((p.name, p.stem))
    if q == norm(row["id"]):
        return 120
    if q in map(norm, paths):
        return 115
    if q in map(norm, names):
        return 110
    exact = [row["id"], row["title"], *names, *paths]
    if needle in map(compact, exact):
        return 100
    tags = [*row.get("aliases", []), *row.get("tags", []), row.get("topic", ""),
            row.get("task", ""), row.get("decision", ""), row["type"]]
    if needle in map(compact, tags):
        return 90
    words = [w for w in re.split(r"[-\s]+", q) if w]
    heading = [compact(text) for text in exact + tags]
    if all(any(w in s for s in heading) for w in words):
        return 80
    # Do not turn Markdown link destinations into spurious body matches.
    body = compact(re.sub(r"\]\([^)]+\)", "]", row["content"]))
    return 55 if all(w in body or any(w in s for s in heading) for w in words) else 0


def compare(kb, claims, domain):
    """Compare explicit claims. Unstructured text is only a candidate for the reader."""
    check(isinstance(claims, list) and 1 <= len(claims) <= 25, "provide 1 to 25 claims")
    findings = []
    fields = ("subject", "property", "scope", "value")
    for claim in claims:
        check(isinstance(claim, dict) and all(valid(claim.get(f), "string") for f in fields)
              and strings(claim.get("source_ids", [])), "claim needs subject, property, scope, value")
        hits, candidates = [], set()
        for key, row in kb.nodes.items():
            if row["domain"] != domain or row["status"] == "retired":
                continue
            if rank(row, claim["subject"]) or rank(row, claim["property"]):
                candidates.add(key)
            for old in row.get("claims", []):
                matches = [norm(old[f]) == norm(claim[f]) for f in fields]
                if not matches[0]:
                    continue
                candidates.add(key)
                if not matches[1]:
                    continue
                if not matches[2]:
                    action = "check_scope"
                elif not matches[3]:
                    action = "conflict"
                elif row["status"] != "reviewed":
                    action = "check_draft"
                elif set(claim.get("source_ids", [])) - set(old["source_ids"]):
                    action = "check_source"
                else:
                    action = "reuse_candidate"
                hits.append({"id": key, "candidate": action, "existing": old})
        labels = {hit["candidate"] for hit in hits}
        action = next((s for s in ("conflict", "check_scope", "check_draft", "check_source",
                                   "reuse_candidate") if s in labels), "inspect_candidates" if candidates else "search_more")
        findings.append({"claim": claim, "action": action, "matches": hits, "read_also": sorted(candidates)})
    return {"findings": findings, "review_required": True,
            "note": "조건과 값은 문자열로 대조했다. 원문, 단위와 독립 출처를 확인하고 문서별 처리를 정한다."}


def preview(kb, changes, reason):
    """Validate the entire projected collection in memory. Never write supplied content."""
    from build import collect, parse
    check(reason.strip() and 1 <= len(changes) <= 12, "reason and 1 to 12 edits required")
    overlay, ids, diffs, impact = {}, set(), [], {}
    for item in changes:
        check(isinstance(item, dict) and set(item) <= {"path", "markdown", "expected_version"}
              and all(valid(item.get(f), "string") for f in ("path",))
              and isinstance(item.get("markdown"), str), "invalid change")
        path, md = item["path"], item["markdown"]
        parts = PurePosixPath(path).parts
        check(len(parts) == 4 and parts[0] == kb.domain and parts[1] in ("L1", "L2", "L3", "shared")
              and not set(parts) & {".", ".."} and path == "/".join(parts)
              and path.endswith(".md") and path not in overlay, "change outside editable knowledge")
        after = parse(md, path)
        key = after["id"]
        check(key not in ids and after["status"] == "draft", "submit a unique draft")
        ids.add(key)
        original = kb.nodes.get(key)
        check(after.get("legacy_paths", []) == (original or {}).get("legacy_paths", []),
              "path history changes require review")
        source = kb.root / path
        check(source.resolve().is_relative_to(kb.root.resolve()) and not source.is_symlink(),
              "invalid file")
        if original:
            check(original["path"] == path and original["version"] == item.get("expected_version")
                  and after["version"] != original["version"], "check ID, path and version")
            before = source.read_text(encoding="utf-8")
            check(parse(before, path) == original, "original changed, rebuild first")
            impact[key] = kb.impact(key)
        else:
            check(not source.exists() and "expected_version" not in item, "existing path or stale ID")
            before = ""
        overlay[path] = md
        diffs.extend(difflib.unified_diff(before.splitlines(), md.splitlines(),
                                          "a/" + path if before else "/dev/null", "b/" + path, lineterm=""))
    candidate = collect(kb.root, overlay)
    current_ids = {k for k, row in candidate["nodes"].items() if row["domain"] == kb.domain}
    check(current_ids == set(kb.nodes) | ids, "unexpected changes")
    return {"status": "review_required", "written": False, "reason": reason,
            "impact": impact, "ids": sorted(ids), "diff": "\n".join(diffs)}


def schema(desc, required=(), **params):
    return {"description": desc, "parameters": {"type": "object", "properties": params,
            "required": list(required), "additionalProperties": False}}


TEXT = {"type": "string", "minLength": 1}
LIST = {"type": "array", "items": TEXT, "uniqueItems": True}
CLAIM = {**schema("확인할 주장", ("subject", "property", "scope", "value"), subject=TEXT,
                  property=TEXT, scope=TEXT, value=TEXT, source_ids=LIST)["parameters"]}
EDIT = schema("변경안", ("path", "markdown"), path=TEXT, markdown=TEXT, expected_version=TEXT)["parameters"]
TOOLS = {
    "search_knowledge": schema("대상 분야에서 ID, 제목, 별칭, 현재와 이전 파일명 및 경로를 찾는다. 원자료는 scope에 sources를 지정한다.",
                               query=TEXT, topic=TEXT, level=TEXT, kind=TEXT, tag=TEXT, scope=TEXT),
    "read_knowledge": schema("문서의 원문, 조건과 상태를 읽는다.", ("id",), id=TEXT),
    "read_source": schema("원출처의 위치와 기록된 근거를 읽는다.", ("id",), id=TEXT),
    "trace_basis": schema("판단에 쓰는 지식과 별도 참고 자료를 따라간다.", ("id",), id=TEXT),
    "impact": schema("원본 또는 출처를 직접 및 간접 인용한 ID를 조회한다.", ("id",), id=TEXT),
    "assess_task": schema("인수가 없으면 현재 업무의 준비 상태를 확인한다. 입력한 결정과 근거는 대상 분야에서만 찾는다.",
                          decisions=LIST, basis=LIST),
    "compare_claims": schema("대상과 조건을 기준으로 기존 주장과 비교한다.", ("claims",),
                             claims={"type": "array", "minItems": 1, "maxItems": 25, "items": CLAIM}),
    "preview_change": schema("초안 전체를 검사하고 원본과의 차이를 반환한다. 저장하지 않는다.",
                             ("reason", "changes"), reason=TEXT,
                             changes={"type": "array", "minItems": 1, "maxItems": 12, "items": EDIT})
}


def check_args(spec, value):
    if spec["type"] == "object":
        check(isinstance(value, dict) and set(spec["required"]) <= value.keys()
              and value.keys() <= spec["properties"].keys(), "check required and unknown arguments")
        for k, v in value.items():
            check_args(spec["properties"][k], v)
    elif spec["type"] == "array":
        check(isinstance(value, list) and spec.get("minItems", 0) <= len(value) <= spec.get("maxItems", 500),
              "invalid list")
        for v in value:
            check_args(spec["items"], v)
        if spec.get("uniqueItems"):
            check(strings(value), "duplicate argument")
    else:
        check(isinstance(value, str) and value.strip(), "empty string")


def draft_criterion(kb, decision, title, id, topic, basis, inputs, rule, exception, hold, result=None):
    """Materialize a proposed decision supplied by the host. Never invent a missing policy."""
    import yaml
    from datetime import date
    from taxonomy import slug
    check(slug(decision) and slug(topic), "use lowercase keys")
    existing = [r["id"] for r in kb.nodes.values() if r.get("decision") == decision]
    if existing:
        return {"action": "inspect_existing", "ids": sorted(existing), "written": False}
    check(id not in kb.reserved_ids and re.fullmatch("[A-Z][A-Z0-9_-]{1,63}", id),
          "choose a new ID")
    check(all(valid(v, "string") for v in (title, rule, exception, hold)), "one paragraph per section")
    state = kb.assess_task(basis=basis)
    if not state["ready"] or any(kb.nodes[k].get("level") not in ("L1", "L2") for k in basis):
        return {"action": "needs_evidence", "readiness": state, "written": False}
    meta = {"id": id, "type": "knowledge", "domain": kb.domain, "level": "L3", "topic": topic,
            "origin": "proposed", "decision": decision, "rule_kind": "evidence", "inputs": inputs,
            "basis": basis, "version": "0.1.0", "updated": date.today().isoformat(), "status": "draft"}
    header = yaml.safe_dump(meta, allow_unicode=True, sort_keys=False)
    md = (f"---\n{header}---\n\n# {title}\n\n## 판단 기준\n\n{rule}\n\n"
          f"## 반례\n\n{exception}\n\n## 보류와 재검토\n\n{hold}\n")
    if result is not None:
        check(valid(result, "string"), "one paragraph for result")
        md += f"\n## 판단 결과\n\n{result}\n"
    return {"action": "review_draft", "markdown": md, "written": False,
            "candidates": kb.search(query=title, level="L3")["results"],
            "note": "기존 기준과 의미를 비교하고 출처를 대조한 뒤 검토한다. 정책을 정하는 데 쓰지 않는다."}


TOOLS["draft_criterion"] = schema(
    "기존 결정 키를 먼저 대조하고, 에이전트가 제시한 조건으로 근거 기반 L3 초안을 만든다.",
    ("decision", "title", "id", "topic", "basis", "inputs", "rule", "exception", "hold"),
    decision=TEXT, title=TEXT, id=TEXT, topic=TEXT, basis={**LIST, "minItems": 1},
    inputs={**LIST, "minItems": 1}, rule=TEXT,
    exception={**TEXT, "description": "어떤 전제가 달라지면 원래 결론을 적용할 수 없는지 설명한다."},
    hold=TEXT, result={**TEXT, "description": "판단 후 남길 결론, 근거와 미확인 범위"})
