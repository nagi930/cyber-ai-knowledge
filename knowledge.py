"""Offline agent interface and read-only worker prefetch."""
import argparse
from collections import defaultdict, deque
from copy import deepcopy
import json
from pathlib import Path, PurePosixPath

from agent import TOOLS, check_args, compare, draft_criterion, norm, preview, rank
from taxonomy import AUX, check, edges, slug, strings, unique_map, validate

ROOT = Path(__file__).resolve().parent
DEFAULT = "knowledge-management"
TASKS = {"register": "knowledge-registration", "revise": "knowledge-revision",
         "review": "knowledge-review", "design": "task-design"}


class Knowledge:
    def __init__(self, task="register", domain=DEFAULT, root=ROOT, catalog=None, *, target_domain=None, view="full"):
        check(view in ("compact", "full"), "invalid view")
        self.view = view
        self.root = Path(root)
        data = catalog if catalog is not None else json.loads((self.root / "catalog.json").read_text("utf-8"))
        validate(data["nodes"], data["sources"], data["types"], TOOLS)
        # The host selects the working domain once. Tool arguments cannot change it.
        self.manager = None
        if target_domain is not None:
            check(domain == DEFAULT and slug(target_domain), "select a knowledge-management task")
            if target_domain != DEFAULT:
                self.manager = Knowledge(task, DEFAULT, self.root, data, view=view)
                check(self.manager.entry, "no reviewed management task")
                domain = target_domain
        self.reserved_ids = set(data["nodes"]) | set(data["sources"]) | {r["id"] for r in data["types"].values()}
        self.domain = domain
        self.nodes = {k: r for k, r in data["nodes"].items() if r["domain"] == domain}
        self.sources = {k: s for k, s in data["sources"].items() if s["domain"] == domain}
        check(self.nodes, "unknown domain")
        self.criteria = unique_map(self.nodes, "decision")
        self.tasks = unique_map(self.nodes, "task")
        self.task = TASKS.get(task, task) if domain == DEFAULT else task
        self.entry = self.nodes.get(self.tasks.get((domain, self.task)))
        if self.manager:
            self.task, self.entry = self.manager.task, self.manager.entry
        self.tools = self.entry["tools"] if self.entry else [t for t in TOOLS if t not in ("preview_change", "draft_criterion", "preservation_plan", "claim_material")]
        self.version = data["version"]

    def start(self):
        check(self.entry, "no reviewed task in this domain")
        state = self.assess_task()
        tools = [{"name": name, **TOOLS[name]} for name in self.tools] if state["ready"] else []
        runner = str(PurePosixPath(self.entry["path"]).parent / self.entry["runner"])
        prompt = self.entry["title"] + "\n\n" + self.entry["content"]
        if self.manager:
            prompt += (f"\n\n이번 작업의 대상 분야는 `{self.domain}`이다. 지식관리 기준은 편집 방법을 정한다. "
                       "분야별 주장과 결정은 대상 분야의 근거로만 판단한다. 근거가 없으면 보류한다.")
        if self.view == "compact" and state["ready"]:
            prompt += ("\n\n간결한 조회를 사용한다. 공통 기준의 참고 문서는 일부만 표시될 수 있다. "
                       "직접 조회에서는 read_knowledge로 원문을 열 수 있다. 사전 조회 자료가 부족하면 필요한 ID와 조건을 명시한다.")
        return deepcopy({"task_domain": self.entry["domain"], "target_domain": self.domain,
                         "runner": runner, "task": self.task, "id": self.entry["id"], "version": self.version,
                         "system": prompt if state["ready"] else "",
                         "readiness": state, "tools": tools})

    def read(self, id):
        check(id in self.nodes, "unknown knowledge ID " + id)
        return deepcopy(self.nodes[id])

    def source(self, id):
        check(id in self.sources, "unknown source " + id)
        return deepcopy(self.sources[id])

    def search(self, query=None, topic=None, level=None, kind=None, tag=None, scope=None):
        check(scope in (None, "shared", "hierarchy", "sources"), "invalid scope")
        results = []
        pool = self.sources if scope == "sources" else self.nodes
        for r in pool.values():
            group = "sources" if scope == "sources" else ("hierarchy" if "level" in r else "shared")
            topics = {r.get("topic")}
            if group == "hierarchy":
                topics.update(PurePosixPath(p).parent.name for p in r.get("legacy_paths", []))
            if ((scope and scope != group) or (level and r.get("level") != level.upper())
                    or (kind and r["type"] != kind) or (tag and tag not in r.get("tags", []))
                    or (topic and norm(topic) not in topics)):
                continue
            score = rank(r, query) if query else 1
            if score:
                results.append({**{k: r[k] for k in ("id", "title", "path", "status", "topic", "level",
                                "type", "decision", "task") if k in r}, "scope": group, "score": score})
        response = {"results": sorted(results, key=lambda r: (-r["score"], r["id"]))}
        if query and not any((scope, topic, level, kind, tag)):
            hits = self.search(query=query, scope="sources")["results"]
            response["source_hits"] = [
                {**r, "evidence_kind": self.sources[r["id"]].get("evidence_kind", "unspecified"),
                 "cited_by": sorted(k for k, row in self.nodes.items() if r["id"] in row.get("source_ids", []))}
                for r in hits]
        if not results:
            response["next"] = ("원자료와 이를 인용한 문서를 확인한다." if response.get("source_hits") else
                                "조회 범위를 확인하고 핵심어 또는 다른 명칭으로 찾는다. 같은 빈 검색은 반복하지 않는다.")
        if self.view == "compact":
            for row in response["results"] + response.get("source_hits", []):
                row.pop("path", None)
                row.pop("score", None)
        return response

    def trace(self, id):
        seen, refs, sources, missing = {}, {}, {}, []

        def visit(key, shared=False):
            row = self.read(key)
            if key in seen or key in refs:
                return
            if shared or "level" not in row:
                refs[key] = row
            else:
                seen[key] = row
            for decision in row.get("decisions", []):
                if (row["domain"], decision) not in self.criteria:
                    missing.append(decision)
            for target in edges(row, self.criteria):
                visit(target)
            for rel in AUX:
                for target in row.get(rel, []):
                    visit(target, True)
            for sid in row.get("source_ids", []):
                sources[sid] = self.source(sid)

        visit(id)
        return {"root": id, "nodes": list(seen.values()), "shared": list(refs.values()),
                "sources": list(sources.values()), "missing_decisions": missing}

    def _trace_view(self, id):
        route = self.trace(id)
        # Never compress a target, its sources, or the internal readiness check.
        if self.view != "compact" or not self.entry or id != self.entry["id"] or self.domain != DEFAULT:
            return route
        route["view"] = "compact"
        for row in route["nodes"] + route["shared"]:
            for field in ("aliases", "tags", "legacy_paths", "runner", "tools", "path"):
                row.pop(field, None)
            if row["id"] == id:
                row.pop("content")
                row["content_in"] = "system"
            elif row.get("level") == "L3":
                text, marker, _ = row["content"].partition("\n## 함께 읽을 원본\n")
                if marker:
                    row["content"] = text.rstrip()
                    row["links_omitted"] = True
            else:
                text, rest, _ = row["content"].partition("\n\n")
                if rest:
                    row["excerpt"] = text
                    row.pop("content")
                    row["partial"] = True
        return route

    def assess_task(self, decisions=None, basis=None):
        current = decisions is None and basis is None
        if current and self.manager:
            return self.manager.assess_task()
        check(not current or self.entry, "supply proposed decisions or basis")
        if current:
            decisions, basis = self.entry["decisions"], [self.entry["id"]]
        decisions, basis = decisions or [], basis or []
        check(strings(decisions) and all(slug(d) for d in decisions) and strings(basis), "invalid task")
        bound, missing, blocked = {}, [], []
        for decision in decisions:
            key = self.criteria.get((self.domain, decision))
            if key:
                bound[decision] = key
            else:
                missing.append(decision)
        for key in [*basis, *bound.values()]:
            if key not in self.nodes:
                blocked.append(key)
                continue
            route = self.trace(key)
            missing.extend(route["missing_decisions"])
            for row in [*route["nodes"], *route["shared"], *route["sources"]]:
                if row["status"] != "reviewed" or row.get("evidence_kind") == "locator":
                    blocked.append(row["id"])
        if not basis and not decisions:
            blocked.append("no_input")
        candidates = {}
        for decision in sorted(set(missing)):
            candidates[decision] = sorted(
                ({"id": r["id"], "status": r["status"]} for r in self.nodes.values()
                 if r.get("decision") == decision), key=lambda r: r["id"])
        return {"ready": not (missing or blocked), "criteria": bound,
                "domain": self.domain, "assessment_of": "active_task" if current else "proposed_task",
                "execution_authority": "not_checked", "case_inputs": "not_checked",
                "unbound_candidates": candidates,
                "absent_decisions": [d for d, rows in candidates.items() if not rows],
                "missing_decisions": sorted(set(missing)), "blocked": sorted(set(blocked)),
                "note": "연결과 검토 상태를 확인했다. 개별 입력의 충분성과 정책 권한은 따로 확인한다."}

    def impact(self, id):
        check(id in self.nodes or id in self.sources, "unknown ID " + id)
        parents = defaultdict(set)
        for k, r in self.nodes.items():
            targets = edges(r, self.criteria) + r.get("source_ids", [])
            for rel in AUX:
                targets.extend(r.get(rel, []))
            for t in targets:
                parents[t].add(k)
            if r.get("decision"):
                # Include pending tasks when reviewing a new or revised criterion.
                parents[k].update(a for a, b in self.nodes.items() if r["decision"] in b.get("decisions", []))
        queue, distance = deque([id]), {id: 0}
        while queue:
            k = queue.popleft()
            for p in sorted(parents[k]):
                if p not in distance:
                    distance[p] = distance[k] + 1
                    queue.append(p)
        return {"id": id, "direct": [k for k, n in distance.items() if n == 1],
                "indirect": [k for k, n in distance.items() if n > 1],
                "tasks": [k for k, n in distance.items() if n and self.nodes[k].get("task")]}

    def call(self, name, arguments):
        check(name in self.tools, "unavailable tool " + name)
        check_args(TOOLS[name]["parameters"], arguments)
        if self.entry:
            check(self.assess_task()["ready"], "task not ready")
        if self.manager and name in ("trace_basis", "read_knowledge", "read_source"):
            # Common guidance stays readable alongside the target, never as its policy.
            key = arguments["id"]
            if key in self.manager.nodes or key in self.manager.sources:
                return self.manager.call(name, arguments)
        if name == "claim_material":
            from claim_review import material
            return material(self, **arguments)
        if name == "preservation_plan":
            from preservation import outline
            return outline(self, **arguments)
        if name == "draft_criterion":
            return draft_criterion(self, **arguments)
        if name == "preview_change":
            return preview(self, **arguments)
        if name == "compare_claims":
            return compare(self, arguments["claims"], self.domain)
        handler = {"search_knowledge": self.search, "read_knowledge": self.read,
                   "read_source": self.source, "trace_basis": self._trace_view,
                   "impact": self.impact, "assess_task": self.assess_task}[name]
        return handler(**arguments)

    def prefetch(self, query=None, topic=None, id=None, claims=None, decisions=None, basis=None,
                 impact_id=None, source_ids=None, claim_input=None):
        packet = {**self.start(), "tools": []}
        if not packet["readiness"]["ready"]:
            return {**packet, "retrieval": "needs_review"}
        packet["route"] = self.call("trace_basis", {"id": self.entry["id"]})
        if claim_input is not None:
            packet["claim_material"] = self.call("claim_material", claim_input)
        if id:
            check(id in self.nodes, "unknown target knowledge ID " + id)
            packet["target"] = self.call("trace_basis", {"id": id})
            # A target lookup does not require permission to enumerate its dependents.
            if "impact" in self.tools:
                packet["impact"] = self.call("impact", {"id": id})
        if "preservation_plan" in self.tools and (id or impact_id):
            ids = list(dict.fromkeys(k for k in (id,impact_id) if k))
            packet["preservation_plan"] = self.call("preservation_plan", {"ids":ids})
        if impact_id is not None:
            packet["related_impact"] = self.call("impact", {"id": impact_id})
        if source_ids is not None:
            check(strings(source_ids), "invalid source_ids")
            packet["requested_sources"] = [self.call("read_source", {"id": k}) for k in source_ids
                                           if k in self.sources]
            packet["missing_sources"] = [k for k in source_ids if k not in self.sources]
        if query or topic:
            args = {k: v for k, v in {"query": query, "topic": topic}.items() if v}
            found = self.call("search_knowledge", args)
            packet["candidates"] = found["results"]
            packet["source_hits"] = found.get("source_hits", [])
            if "next" in found:
                packet["search_hint"] = found["next"]
        checks = {k: v for k, v in {"decisions": decisions, "basis": basis}.items() if v is not None}
        if checks:
            packet["assessment"] = self.call("assess_task", checks)
        if claims is not None:
            packet["comparison"] = self.call("compare_claims", {"claims": claims})
        return {**packet, "retrieval": "context_found"}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("command", choices=["start", "check", "call", "prefetch"])
    p.add_argument("args", nargs="*")
    p.add_argument("--task", default="register")
    p.add_argument("--view", choices=["full", "compact"], default="full")
    p.add_argument("--domain", default=DEFAULT)
    p.add_argument("--target-domain", help="지식관리 도구로 검토할 분야")
    args = p.parse_args()
    if args.target_domain is not None and args.command == "check":
        p.error("use check --domain to check a domain's own tasks")
    kb = Knowledge(args.task, args.domain, target_domain=args.target_domain, view=args.view)
    if args.command == "check":
        statuses = {task: Knowledge(task, kb.domain).assess_task() for _, task in kb.tasks}
        print(json.dumps({"items": len(kb.nodes), "tasks": statuses}, ensure_ascii=False, indent=2))
        return int(any(not r["ready"] for r in statuses.values()))
    if args.command == "start":
        result = kb.start()
    elif args.command == "call":
        check(len(args.args) in (1, 2), "call TOOL [JSON]")
        result = kb.call(args.args[0], json.loads(args.args[1]) if len(args.args) > 1 else {})
    else:
        result = kb.prefetch(**json.loads(args.args[0] if args.args else "{}"))
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, TypeError, KeyError) as exc:
        raise SystemExit(str(exc))
