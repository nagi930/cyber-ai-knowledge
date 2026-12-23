"""Compile domain-first Markdown to reproducible indexes. All writes are derived files."""
import argparse
import json
import re
from datetime import date
from pathlib import Path
from urllib.parse import unquote

import yaml

from agent import TOOLS
from knowledge import Knowledge, ROOT
from taxonomy import CORE, LEVELS, STATES, check, slug, strings, validate

VERSION = "0.16.1"


class UniqueLoader(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        mapping = super().construct_mapping(node, deep)
        check(len(mapping) == len(node.value), "duplicate frontmatter key")
        return mapping


def parse(text, path):
    head, marker, body = text.partition("\n---\n")
    check(head.startswith("---\n") and marker and body.strip().startswith("# "), "need frontmatter and H1 " + path)
    try:
        meta = yaml.load(head[4:], Loader=UniqueLoader)
    except yaml.YAMLError as error:
        raise ValueError("invalid YAML " + path) from error
    check(isinstance(meta, dict) and not {"path", "title", "content"} & meta.keys(), "bad metadata " + path)
    for key in ("id", "type", "status", "version", "updated"):
        check(isinstance(meta.get(key), str) and meta[key].strip(), "missing " + key + " " + path)
    check(re.fullmatch("[A-Z][A-Z0-9_-]{1,63}", meta["id"]) and meta["status"] in STATES,
          "invalid ID or status " + path)
    date.fromisoformat(meta["updated"])
    check(re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", meta["version"]), "invalid version " + path)
    title, _, content = body.strip().partition("\n")
    check(title[2:].strip() and content.strip(), "empty title or body " + path)
    return {**meta, "path": path, "title": title[2:].strip(), "content": content.strip()}


def check_links(root, documents, overlay=None):
    """Check local inline links against projected files, including regenerated indexes."""
    root = root.resolve()
    overlay = overlay or {}
    for path, text in documents.items():
        prose = re.sub(r"^```.*?^```[ \t]*$", "", text, flags=re.M | re.S)
        for link in re.findall(r"\]\(([^)\n]+)\)", prose):
            if link.startswith(("https://", "http://", "mailto:")):
                continue
            dest, _, anchor = link.partition("#")
            name = unquote(dest)
            check(" " not in dest and not Path(name).is_absolute(), "invalid link " + path + " -> " + link)
            src = root / path
            target = (src.parent / name if name else src).resolve()
            check(target.is_relative_to(root), "link outside root " + path + " -> " + link)
            rel = target.relative_to(root).as_posix()
            check(rel in overlay or target.exists(), "broken link " + path + " -> " + link)
            if anchor:
                check(rel in overlay or target.is_file(), "invalid anchor target " + path)
                body = overlay[rel] if rel in overlay else target.read_text(encoding="utf-8")
                headings = re.findall(r"^#+ (.*)$", body, re.M)
                ids = {re.sub(r"[^\w\s-]", "", h.lower()).strip().replace(" ", "-") for h in headings}
                check(unquote(anchor) in ids, "broken anchor " + path + " -> " + link)


def collect(root, overlay=None):
    overlay = overlay or {}
    files = {p.relative_to(root).as_posix() for p in root.rglob("*.md")
             if not any(s.startswith(".") for s in p.relative_to(root).parts)}
    nodes, sources, types, ids = {}, {}, {}, set()
    for path in sorted(files | overlay.keys()):
        parts = Path(path).parts
        if parts[0] in ("examples", "authoring", "tests") or len(parts) == 1 or path == "types/README.md":
            continue
        if len(parts) == 2 and parts[1] in ("INDEX.md", "README.md"):
            continue
        check(not (root / path).is_symlink(), "unexpected link " + path)
        text = overlay[path] if path in overlay else (root / path).read_text(encoding="utf-8")
        row = parse(text, path)
        key = row["id"]
        check(key not in ids, "duplicate ID " + key)
        ids.add(key)
        if parts[0] == "types":
            name = row["key"]
            scope = "core" if name in CORE else row["domain"]
            check(row["type"] == "type-definition" and slug(scope) and name not in types
                  and path == f"types/{scope}/{name}.md", "type definition path " + path)
            types[name] = row
            continue
        domain = parts[0]
        check(slug(domain), "domain " + domain)
        if parts[1] == "sources":
            check(len(parts) == 3 and row["type"] == "source" and row.get("origin") in
                  ("project", "public", "policy", "synthetic"), "invalid source " + path)
            artifacts = row.get("artifacts", [])
            check(strings(artifacts), "artifacts " + path)
            for ref in artifacts:
                file = (root / ref).resolve()
                check(not Path(ref).is_absolute() and file.is_relative_to(root.resolve()) and file.is_file(),
                      "source artifact missing " + ref)
            if row["origin"] == "public":
                check(row.get("url", "").startswith("https://") and row.get("publisher")
                      and row.get("locator") and date.fromisoformat(row["checked_on"]), "source details " + path)
            if row["origin"] == "policy":
                check(row.get("owner") and row.get("locator") and row.get("effective"), "policy details " + path)
            sources[key] = {**row, "domain": domain}
        else:
            check(row.get("domain") == domain and parts[1] in (*LEVELS, "shared"), "invalid layout " + path)
            nodes[key] = row
    validate(nodes, sources, types, TOOLS)
    for row in nodes.values():
        if row.get("level") != "L4":
            continue
        runner = (root / row["path"]).parent / row["runner"]
        check(runner.is_file() and runner.resolve() == root.resolve() / runner.relative_to(root)
              and runner.stat().st_size, "missing or invalid runner " + row["id"])
    check_links(root, {r["path"]: r["content"] for r in [*nodes.values(), *sources.values()]}, overlay)
    return {"version": VERSION, "types": types, "nodes": nodes, "sources": sources}


def index_page(data, only=None):
    prefix = only + "/" if only else ""
    rows = [r for r in data["nodes"].values() if not only or r["domain"] == only]
    domains = sorted({r["domain"] for r in rows})
    title = "지식관리" if only == "knowledge-management" else only or "전체"
    lines = ["---", "id: INDEX-" + (only or "all").upper(), "type: guide", "status: reviewed",
             "version: " + VERSION, "updated: '" + max(r["updated"] for r in rows) + "'",
             "---", "", f"# {title} 지식 색인", "", " / ".join(f"[{k} {v}](#{k.lower()}-{v.replace(' ', '-')})"
             for k, v in LEVELS.items()) + " / [공통 자료](#공통-자료)", ""]
    if only:
        lines.extend(["[전체 계층 색인](../INDEX.md) / [처음 읽는 순서](../README.md)", ""])
    else:
        lines.extend(["도메인별 보기  " + " / ".join(f"[{d}]({d}/INDEX.md)" for d in domains), ""])
    for level, label in [*LEVELS.items(), (None, "공통 자료")]:
        group = [r for r in rows if r.get("level") == level]
        lines.extend(["## " + ((level + " ") if level else "") + label, ""])
        if not group:
            lines.extend(["아직 등록된 문서가 없습니다.", ""])
            continue
        lines.extend(["| 문서 | 도메인 | ID | 상태 |", "| --- | --- | --- | --- |"])
        for r in sorted(group, key=lambda row: (row["domain"], row["path"])):
            state = r["status"]
            if level == "L4" and state == "reviewed":
                kb = Knowledge(r["task"], r["domain"], catalog=data)
                state = "준비됨" if kb.assess_task()["ready"] else "근거 보완 필요"
            state = {"reviewed": "검토 완료", "draft": "초안", "retired": "대체됨"}.get(state, state)
            t = r["title"].replace("|", "&#124;")
            lines.append(f"| [{t}]({r['path'].removeprefix(prefix).replace(' ', '%20')}) | {r['domain']} | `{r['id']}` | {state} |")
        lines.append("")
    lines.extend(["## 원자료", ""])
    for k, row in data["sources"].items():
        if not only or row["domain"] == only:
            lines.append(f"- [{row['title']}]({row['path'].removeprefix(prefix).replace(' ', '%20')}) (`{k}`)")
    return "\n".join(lines) + "\n"


def generate(root=ROOT):
    data = collect(root)
    encode = lambda obj: json.dumps(obj, ensure_ascii=False, indent=2) + "\n"
    out = {"catalog.json": encode(data), "tools.json": encode([{"name": k, **v} for k, v in TOOLS.items()]),
           "INDEX.md": index_page(data)}
    for domain in sorted({r["domain"] for r in data["nodes"].values()}):
        out[domain + "/INDEX.md"] = index_page(data, domain)
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    changed = []
    outputs = generate()
    docs = {p.relative_to(ROOT).as_posix(): p.read_text(encoding="utf-8")
            for p in ROOT.rglob("*.md")
            if not any(s.startswith(".") for s in p.relative_to(ROOT).parts)}
    docs.update({path: value for path, value in outputs.items() if path.endswith(".md")})
    check_links(ROOT, docs, docs)
    for path, value in outputs.items():
        target = ROOT / path
        if target.is_file() and target.read_text(encoding="utf-8") == value:
            continue
        changed.append(path)
        if not args.check:
            target.write_text(value, encoding="utf-8")
    print(f"{len(changed)} changed", *changed)
    return int(args.check and bool(changed))


if __name__ == "__main__":
    raise SystemExit(main())
