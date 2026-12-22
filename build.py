"""Compile Markdown knowledge into offline exports. Only the editor needs PyYAML."""
import argparse
import json
import re
from datetime import date

import yaml

from knowledge import FILES, ROOT, index, require
from taxonomy import CORE, TASK_FOLDERS, validate_records

VERSION = "0.11.0"



class UniqueLoader(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        mapping = super().construct_mapping(node, deep=deep)
        require(len(mapping) == len(node.value), "duplicate frontmatter key")
        return mapping


def parse(text):
    head, sep, body = text.partition("\n---\n")
    require(head.startswith("---\n") and sep and body.lstrip().startswith("# "),
            "expected YAML frontmatter and H1")
    meta = yaml.load(head[4:], Loader=UniqueLoader)
    require(isinstance(meta, dict), "YAML object required")
    for key in ("id", "type", "status", "version", "updated"):
        require(isinstance(meta.get(key), str) and meta[key].strip(), "missing or invalid " + key)
    require(meta["status"] == "draft", "this release only publishes draft examples")
    date.fromisoformat(meta["updated"])
    title, _, content = body.strip().partition("\n")
    return meta, title[2:].strip(), content.strip()


def refs(row, name):
    items = row.get(name, [])
    require(isinstance(items, list) and all(isinstance(v, str) and v for v in items)
            and len(items) == len(set(items)), f"invalid {name} in {row['id']}")
    return items


def generate():
    docs, sources, pairs, tasks, topics, rules = [], [], [], {}, {}, []
    paths = {}
    types, levels, shared = {}, {}, {}
    for area in ["types", "authoring", *FILES, "shared", "sources", "examples/pairs"]:
        for file in sorted((ROOT / area).rglob("*.md")):
            if area == "authoring" and file.stem not in FILES:
                continue
            path = file.relative_to(ROOT).as_posix()
            try:
                meta, title, text = parse(file.read_text(encoding="utf-8"))
            except (ValueError, yaml.YAMLError) as exc:
                raise ValueError(f"{path} / {exc}") from exc
            key = meta["id"]
            require(key not in paths, "duplicate ID " + key)
            paths[key] = path
            if area == "types":
                if path == "types/README.md":
                    continue
                name = meta["key"]
                folder = "core" if name in CORE else meta.get("domain")
                require(meta["type"] == "type-definition" and name not in types and
                        folder and path == f"types/{folder}/{name}.md", "type path " + path)
                types[name] = {**meta, "title": title, "path": path}
                continue
            if area == "authoring":
                level = meta["level"]
                require(meta["type"] == "계층별 작성 지침" and level not in levels and
                        path == f"authoring/{level}.md", "level path " + path)
                levels[level] = {"title": meta["label"], "path": path,
                                 "origin": meta["origin"], "required_links": meta["required_links"]}
                continue
            if area == "shared":
                if path != "shared/README.md":
                    shared[key] = {**meta, "title": title, "path": path, "content": text.strip()}
                continue
            if area == "sources":
                note = text.split("\n\n[공식 자료 열기]", 1)[0].strip()
                require(meta["type"] == "출처" and meta["url"] in text, "source link " + key)
                date.fromisoformat(meta["checked_on"])
                sources.append({**meta, "path": path, "title": title, "note": note})
                continue
            if area == "examples/pairs":
                require(meta["synthetic"] is True and meta["group_id"] == key, "bad example " + key)
                pair = {k: meta[k] for k in ("topic", "group_id", "synthetic", "fixed", "vary", "variants")}
                if "variant_field" in meta:
                    field = meta["variant_field"]
                    require(isinstance(field, str) and field.isidentifier() and
                            field not in pair["fixed"], "invalid variant field " + key)
                    pair["variant_field"] = field
                pairs.append(pair)
                continue
            require(meta["level"] == area, "wrong folder " + key)
            if meta["type"] == "시작 프롬프트":
                task = meta["task"]
                require(path == f"L4/{task}.md", "wrong prompt path " + path)
                require(area == "L4" and task not in tasks, "invalid prompt " + key)
                require(task in TASK_FOLDERS, "unknown task " + key)
                tasks[task] = {"prompt": path, "tools": refs(meta, "tools"), "folder": TASK_FOLDERS[task]}
                continue
            for field in ("basis", "source_ids", "cves", "mentions"):
                refs(meta, field)
            require("basis" in meta and "source_ids" in meta, "missing links " + key)
            content = text.split("\n## 근거와 출처", 1)[0].strip()
            if meta["type"] == "waf-signature":
                require(area == "L1" and "cves" in meta, "invalid rule " + key)
                fields = ("waf_vendor", "signature", "group", "field")
                require(all(isinstance(meta.get(f), str) and meta[f] for f in fields), "rule fields " + key)
                rules.append({"fact": key, **{f: meta[f] for f in (*fields, "cves", "edition") if f in meta}})
                content = content.removeprefix("**검사 대상**  " + meta["field"]).strip()
            if area == "L2" and "attack" in meta:
                topic = meta["topic"]
                require(not meta.get("waf_vendor") and topic not in topics and re.fullmatch("[A-Z0-9_-]+", topic),
                        "invalid topic definition " + topic)
                topics[topic] = {"title": meta["attack"], "domain": meta["domain"],
                                 "folder": meta.get("topic_folder"), "aliases": refs(meta, "aliases")}
            docs.append({**meta, "title": title, "content": content, "path": path})

    by_id = index(docs)
    ledger = index(sources)
    validate_records(types, levels, by_id, shared, ledger)
    cves = index([d for d in docs if d["type"] == "vulnerability-advisory"], "cve")
    require(set(tasks) == {"triage", "evaluate", "select"}, "missing task")
    for doc in docs:
        require(doc["topic"] in topics and topics[doc["topic"]]["domain"] == doc["domain"], "invalid knowledge " + doc["id"])
        if doc["level"] == "L4":
            require(doc["task"] in tasks, "unknown task " + doc["id"])
        for key in doc.get("cves", []):
            require(key in cves and cves[key]["id"] in doc["basis"], "missing CVE basis " + key)
        for ref in doc.get("cves", []) + doc.get("mentions", []):
            require(ref in cves and cves[ref]["topic"] == doc["topic"], "bad CVE link " + ref)
    for key, doc in cves.items():
        require(re.fullmatch(r"CVE-\d{4}-\d{4,}", key) and doc["product"], "bad CVE " + key)

    for task in tasks:
        entries = [r for r in docs if r.get("task") == task and not r.get("waf_vendor")]
        require(index(entries, "topic").keys() == topics.keys(), "incomplete topic entries " + task)
    out = {path: [r for r in docs if r["level"] == level] for level, path in FILES.items()}
    for level, spec in levels.items():
        spec["types"] = sorted({r["type"] for r in out[FILES[level]]})
    out["shared/catalog.json"] = list(shared.values())
    out["catalog.json"] = {"version": VERSION, "status": "draft", "topics": topics,
                           "levels": levels, "tasks": tasks, "types": types}
    out["examples/pairs.json"] = pairs
    out["L1/sources.json"] = {"checked_on": min(s["checked_on"] for s in sources), "sources": sources}
    out["L1/rules.json"] = rules
    result = {p: json.dumps(data, ensure_ascii=False, indent=2) + "\n" for p, data in out.items()}
    result["INDEX.md"] = render_index(topics, docs, cves, rules, by_id)
    return result


def render_index(topics, docs, cves, rules, by_id):
    def link(doc, title):
        return f"[{title}]({doc['path']})"

    lines = ["---", "id: INDEX", "type: 지식 색인", "status: draft", f"version: {VERSION}",
             "updated: '" + max(d["updated"] for d in docs) + "'", "---", "", "# 지식 색인", "",
             "지식 문서의 프론트매터에서 생성한 색인이다. 아래 링크로 개별 원본을 열 수 있다.", "",
             "[계층 안내](AUTHORING.md) / [유형 사전](types/README.md) / [공통 자료](shared/README.md)", "",
             "## 주제별 원본 디렉터리", "",
             "| 주제 | 코드 | 폴더명 | L1 사실과 명세 | L2 처리 원리 | L3 판단 기준 | L4 업무 지침 |",
             "| --- | --- | --- | --- | --- | --- | --- |"]
    for key, topic in topics.items():
        folders = [f"[{level}]({level}/{topic['domain']}/{topic['folder']})" for level in FILES]
        lines.append("| " + " | ".join([topic["title"], f"`{key}`", f"`{topic['folder']}`", *folders]) + " |")
    lines.extend(["", "## 공격 유형별 업무 시작점", "",
             "| 유형 | 원리 | 기준과 반례 | 분석 | 평가 | 선정 |", "| --- | --- | --- | --- | --- | --- |"])
    for key, topic in topics.items():
        rows = [r for r in docs if r["topic"] == key and not r.get("waf_vendor")]
        mech = next(d for d in rows if d["level"] == "L2" and "attack" in d)
        criteria = " / ".join(link(d, d["title"]) for d in rows if d["level"] == "L3")
        tasks = [next(d for d in rows if d.get("task") == t) for t in ("triage", "evaluate", "select")]
        lines.append("| " + " | ".join([key, link(mech, topic["title"]), criteria,
                                        *(link(d, label) for d, label in zip(tasks, ("분석", "평가", "선정")))]) + " |")
    lines.extend(["", "## React2Shell 제품별 분석 경로", "",
                  "**합성 실습** / [F5](examples/f5-react2shell.md) / [파이오링크](examples/piolink-react2shell.md) / [펜타시큐리티](examples/wapples-react2shell.md) / [모니터랩](examples/monitorapp-react2shell.md) / [같은 요청의 네 가지 분석 비교](examples/vendors.md)", "",
                  "| 벤더 | L4 지침 | L3 기준 | L2 해석 | L1 사실 |",
                  "| --- | --- | --- | --- | --- |"])
    # Each vendor appears once, even when it has separate task procedures.
    procedures = [d for d in docs if d["level"] == "L4" and d["topic"] == "RSC" and d.get("waf_vendor")]
    task_labels = {"triage": "관제", "evaluate": "평가", "select": "사례 선정"}
    for vendor in dict.fromkeys(d["waf_vendor"] for d in procedures):
        rows = [d for d in docs if d["topic"] == "RSC" and d.get("waf_vendor") == vendor]
        tasks = [link(d, label) for task, label in task_labels.items()
                 for d in rows if d.get("task") == task]
        cells = [vendor, " / ".join(tasks)]
        for level in ("L3", "L2", "L1"):
            cells.append(", ".join(link(d, d["id"]) for d in rows if d["level"] == level))
        lines.append("| " + " | ".join(cells) + " |")
    lines.extend(["", "## CVE별 공지와 규칙", "",
                  "직접 연결에는 공개 자료에서 대응을 확인한 전체 규칙 식별자만 센다. 참고 자료에는 별도로 확인한 부분 ID나 묶음 공지가 포함된다. 0건은 이 저장소의 수집 범위를 뜻한다.", "",
                  "| CVE | 제품 | 유형 | 직접 연결 | 참고 자료 |", "| --- | --- | --- | ---: | --- |"])
    for key, d in sorted(cves.items()):
        refs = [link(r, r["id"]) for r in docs if key in r.get("mentions", [])]
        count = sum(key in r["cves"] for r in rules)
        lines.append(f"| {link(d, key)} | {d['product']} | {d['topic']} | {count} | {', '.join(refs) or '없음'} |")
    lines.extend(["", "## 제품별 규칙", ""])
    for vendor in sorted({r["waf_vendor"] for r in rules}):
        lines.extend([f"### {vendor}", "", "| 규칙 원본 | 유형 | 검사 대상 | 공지에서 연결한 CVE |",
                      "| --- | --- | --- | --- |"])
        for rule in rules:
            if rule["waf_vendor"] == vendor:
                d = by_id[rule["fact"]]
                assoc = ", ".join(link(cves[k], k) for k in rule["cves"]) or "유형 참고"
                lines.append(f"| {link(d, rule['signature'])} | {d['topic']} | {rule['field']} | {assoc} |")
        lines.append("")
    lines.extend(["## 지식 ID로 원본 찾기", "",
                  "경로와 파일명이 바뀌어도 문서 ID로 찾을 수 있다.", "",
                  "| ID | 계층 | 유형 | 제목 |", "| --- | --- | --- | --- |"])
    for d in sorted(docs, key=lambda d: d["id"]):
        title = d["title"].replace("|", "&#124;")
        lines.append(f"| `{d['id']}` | {d['level']} | `{d['type']}` | {link(d, title)} |")
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    changes = []
    for path, text in generate().items():
        file = ROOT / path
        if not file.exists() or file.read_text(encoding="utf-8") != text:
            changes.append(path)
            if not args.check:
                file.parent.mkdir(parents=True, exist_ok=True)
                file.write_text(text, encoding="utf-8")
    if args.check and changes:
        parser.error("stale files: " + ", ".join(changes))
    print(f"{len(changes)} changed")


if __name__ == "__main__":
    main()
