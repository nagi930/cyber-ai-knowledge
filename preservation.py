"""Derive a read-only baseline from the old domain and audit a separate projection."""
import argparse
from collections import defaultdict, deque
from hashlib import sha256
import json
from pathlib import Path
import posixpath
import re
from urllib.parse import unquote

from taxonomy import AUX, check


def fingerprint(value):
    raw = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return sha256(raw.encode("utf-8")).hexdigest()


def slug(title):
    # Same fragment convention as build.check_links.
    return re.sub(r"[^\w\s-]", "", title.lower()).strip().replace(" ", "-")


def normalize(text):
    return " ".join(text.split())


def sections(row, owners):
    """Record the origin and the fragment of each local, inline Markdown link."""
    parts = {"": []}
    links, ambiguous = [], []
    anchor = ""
    path = row["path"]

    def link(match):
        url = match.group(1)
        if url.startswith(("https://", "http://", "mailto:")):
            return match.group(0)
        filename, _, fragment = url.partition("#")
        target = posixpath.normpath(posixpath.join(posixpath.dirname(path), unquote(filename))) if filename else path
        links.append(dict(section=anchor, target=owners.get(target, "path:"+target), fragment=unquote(fragment)))
        return ""

    # Fenced text is evidence, but examples inside it are not dependencies.
    fence = False
    for line in row["content"].splitlines():
        if re.match(r"^\s*(?:```|~~~)",line):
            fence = not fence
        elif not fence:
            heading = re.match(r"^#{2,6} (.+)$",line)
            if heading:
                anchor = slug(heading[1])
                if anchor in parts:
                    ambiguous.append(anchor)
                parts.setdefault(anchor, [])
                continue
            line = re.sub(r"!?\[[^\]\n]*\]\(([^)\n]+)\)",link,line)
        parts[anchor].append(line)
    text = {k:normalize("\n".join(lines)) for k,lines in parts.items()}
    return text, links, sorted(set(ambiguous))


def describe(kb):
    """No knowledge of any future paths, target IDs or proposed edits."""
    rows = {**kb.nodes, **kb.sources}
    owners = {row["path"]:key for key,row in rows.items()}
    docs = {}
    candidates = defaultdict(list)
    for key,row in kb.nodes.items():
        if row.get("decision") and row["status"]=="draft":
            candidates[row["decision"]].append(key)
    skip = {"path","version","updated","title","content","status","aliases","tags","legacy_paths",
            "claims","basis","source_ids",*AUX}
    for key,row in sorted(rows.items()):
        text, links, ambiguous = sections(row, owners)
        facts = []
        for claim in row.get("claims", []):
            hits = [h for h,v in text.items() if normalize(claim["value"]) in v]
            located = hits[0] if len(hits)==1 and hits[0] not in ambiguous else None
            facts.append(dict(claim=claim,section=located))
        refs = {name:sorted(row.get(name,[])) for name in ("source_ids",*AUX)}
        refs["basis"] = sorted(row.get("basis",[]))
        # A temporarily unbound decision remains a dependency even in draft.
        bound = []
        for decision in row.get("decisions",[]):
            active = kb.criteria.get((kb.domain,decision))
            if active:
                bound.append(active)
            elif len(candidates[decision])==1:
                bound.extend(candidates[decision])
        refs["decisions"] = sorted(bound)
        docs[key] = dict(path=row["path"],version=row["version"],status=row["status"],
                         level=row.get("level",row["type"]), facts=facts, links=links, refs=refs,
                         sections=text, ambiguous=ambiguous,
                         fields={k:v for k,v in row.items() if k not in skip},
                         title=row["title"],legacy=row.get("legacy_paths",[]),
                         revision=fingerprint(row))
    return docs


def record(kb):
    body = dict(format=1, domain=kb.domain, documents=describe(kb))
    # Materialize a detached snapshot even when the caller supplied an in-memory catalog.
    return json.loads(json.dumps({**body,"fingerprint":fingerprint(body)},ensure_ascii=False))


def capture(root, domain):
    from build import collect
    from knowledge import Knowledge
    return record(Knowledge(root=root,domain=domain,catalog=collect(root)))


def bind(kb):
    """Require the saved catalog and authored Markdown to agree."""
    from build import collect
    current = collect(kb.root)
    for name, known in (("nodes",kb.nodes),("sources",kb.sources)):
        disk = {k:r for k,r in current[name].items() if r["domain"]==kb.domain}
        check(known==disk,"대상 분야가 색인과 다릅니다. 색인을 갱신하고 변경 전 기록을 다시 확인하세요.")
    return record(kb)


def readers(docs, ids):
    reverse = defaultdict(set)
    for key,row in docs.items():
        targets = {k for values in row["refs"].values() for k in values}
        targets.update(link["target"] for link in row["links"])
        for target in targets:
            reverse[target].add(key)
    queue = deque(ids)
    dist = dict.fromkeys(ids,0)
    while queue:
        key = queue.popleft()
        for parent in sorted(reverse[key]):
            if parent not in dist:
                dist[parent] = dist[key]+1
                queue.append(parent)
    return dict(direct=sorted(k for k,v in dist.items() if v==1),
                indirect=sorted(k for k,v in dist.items() if v>1),
                tasks=sorted(k for k in dist if docs[k]["level"]=="L4"))


def outline(kb, ids):
    check(all(k in kb.nodes or k in kb.sources for k in ids),"unknown ID in target domain")
    baseline = bind(kb)
    docs = baseline["documents"]
    items = []
    for k in ids:
        row = docs[k]
        usage = readers(docs,[k])
        citations = [dict(reader=p,fragment=l["fragment"],section=l["section"])
                     for p in usage["direct"] for l in docs[p]["links"] if l["target"]==k]
        facts = row["facts"]
        # A short trace to source text is useful even when no claim was annotated.
        candidates = [dict(section=h,quote=text[:150],partial=len(text)>150)
                      for h,text in row["sections"].items() if text]
        items.append(dict(id=k, version=row["version"], facts=facts, citations=citations,
                          dependencies={k:v for k,v in row["refs"].items() if v},
                          sections=list(row["sections"]), impact=usage,
                          text_samples=candidates[:3], more_sections=len(candidates)>3,
                          inspect_text=not facts or any(f["section"] is None for f in facts)))
    return dict(domain=kb.domain, fingerprint=baseline["fingerprint"],items=items,written=False,
                note="section은 원문에서 값이 한 곳에 있을 때 찾은 위치다. 빈 문자열은 첫 절 앞, null은 위치 미확인이다. 본문의 예외와 권한을 직접 확인한다.")


def supports(row, fact, fragment):
    """Require the same scoped, sourced claim at the actual link destination."""
    for current in row["facts"]:
        h = current["section"]
        if current["claim"]!=fact["claim"]:
            continue
        if fragment and h!=fragment:
            continue
        if h is not None and h not in row["ambiguous"]:
            return True
    return False


def locate(old, new, issue):
    # Mapping keys are (old document, old section); a document may split many ways.
    destinations = defaultdict(set)
    transfers = []
    for key,before in old.items():
        after = new.get(key)
        if not after:
            issue("missing_document",key)
            continue
        for fact in before["facts"]:
            h, claim = fact["section"],fact["claim"]
            if h is not None and (h not in after["sections"] or h in after["ambiguous"]):
                issue("missing_section",key,section=h)
                continue
            if fact in after["facts"]:
                destinations[key,h].add(key)
                continue
            same_property = [other["claim"] for other in after["facts"]
                             if all(other["claim"][field]==claim[field]
                                    for field in ("subject","property","scope"))]
            if same_property:
                issue("changed_fact",key,review=True,previous=claim,current=same_property)
                continue
            if h is None:
                issue("uncertain_location",key,review=True,claim=claim)
                continue
            links = [l for l in after["links"] if l["section"]==h and l["target"] in new
                     and new[l["target"]]["level"]!="source"]
            valid = {l["target"] for l in links
                     if new[l["target"]]["status"]!="retired" and
                     supports(new[l["target"]],fact,l["fragment"])}
            if not valid:
                issue("fact_or_destination_changed",key,section=h,claim=claim,
                      candidates=sorted({l["target"] for l in links}))
                continue
            if len(valid)!=1 or len(links)!=1:
                issue("ambiguous_destination",key,review=True,section=h,claim=claim)
                continue
            dest = next(iter(valid))
            # A matching field cannot account for qualifications in prose.
            matching = [f["section"] for f in new[dest]["facts"] if f["claim"]==claim]
            if len(matching)!=1 or before["sections"][h] not in new[dest]["sections"].get(matching[0],""):
                issue("qualifier_check",key,review=True,section=h,target=dest)
            if new[dest]["level"]!=before["level"] or set(new[dest]["refs"]["source_ids"])!=set(claim["source_ids"]):
                issue("destination_scope",key,review=True,section=h,target=dest)
            destinations[key,h].add(dest)
            transfers.append(dict(origin=key,section=h,target=dest,claim=claim))
    return destinations, transfers


def check_reader(key, before, after, old, new, mapping, issue):
    expected = defaultdict(set)
    used = set()
    for link in before["links"]:
        target, fragment = link["target"], link["fragment"]
        moved = mapping.get((target,fragment),set())
        if (not fragment and target in old and target in new
                and len(old[target]["facts"])>1 and old[target]["facts"]!=new[target]["facts"]):
            issue("citation_scope",key,review=True,target=target)
        if len(moved)>1:
            issue("multiple_facts",key,review=True,target=target,section=fragment)
            continue
        actual = after["links"]
        dest = next(iter(moved),target)
        if dest==target:
            if link not in actual:
                issue("link_changed",key,link=link)
            if target in old and target in new and old[target]["facts"]!=new[target]["facts"] and not moved:
                issue("citation_scope",key,review=True,target=target,section=fragment)
        else:
            relevant = [f for f in old[target]["facts"] if f["section"]==fragment]
            matches = [l for l in actual if l["section"]==link["section"] and l["target"]==dest
                       and all(supports(new[dest],f,l["fragment"]) for f in relevant)]
            if not matches or link in actual:
                issue("wrong_citation",key,link=link,expected=dest)
            else:
                used.update((l["section"],dest,l["fragment"]) for l in matches)
        if target in before["refs"]["basis"]:
            expected[target].add(dest)
    basis = set()
    for target in before["refs"]["basis"]:
        basis.update(expected.get(target,{target}))
        if target not in expected and target in new and old[target]["facts"]!=new[target]["facts"]:
            issue("basis_scope",key,review=True,target=target)
    for relation, values in before["refs"].items():
        need = basis if relation=="basis" else set(values)
        got = set(after["refs"][relation])
        if need-got:
            issue("dependency_lost",key,relation=relation,expected=sorted(need),actual=sorted(got))
        elif got-need:
            issue("dependency_added",key,review=True,relation=relation,added=sorted(got-need))
    return used


def audit(baseline, kb):
    check(isinstance(baseline,dict) and set(baseline)=={"format","domain","documents","fingerprint"}
          and baseline["format"]==1 and baseline["domain"]==kb.domain
          and isinstance(baseline["documents"],dict) and baseline["documents"],
          "invalid domain or baseline format")
    check(fingerprint({k:v for k,v in baseline.items() if k!="fingerprint"})==baseline["fingerprint"],
          "baseline fingerprint mismatch")
    old, new = baseline["documents"], describe(kb)
    problems, pending = [], []

    def issue(code, key, review=False, **details):
        (pending if review else problems).append(dict(code=code,id=key,**details))

    mapping, moves = locate(old,new,issue)
    changed = sorted(k for k in old if old[k]!=new.get(k))
    added = sorted(new.keys()-old.keys())
    for key,before in old.items():
        after = new.get(key)
        # An unchanged reader may still point at the wrong section after a split.
        if not after:
            continue
        if before["level"]!=after["level"]:
            issue("role_changed",key)
        if before["path"]!=after["path"] or not set(before["legacy"])<=set(after["legacy"]):
            issue("path_changed",key,review=True)
        if before["status"]!="retired" and after["status"]=="retired":
            issue("retired",key,review=True)
        if before["ambiguous"]!=after["ambiguous"]:
            issue("ambiguous_heading",key,review=True)
        if before["fields"]!=after["fields"]:
            issue("metadata_changed",key,review=True)
        if before["revision"]!=after["revision"] and before["status"]=="reviewed":
            prior = tuple(map(int,before["version"].split(".")))
            current = tuple(map(int,after["version"].split(".")))
            if current<=prior:
                issue("stale_version",key,previous=before["version"],current=after["version"])
        used = check_reader(key,before,after,old,new,mapping,issue)
        local = {m["section"] for m in moves if m["origin"]==key}
        for link in after["links"]:
            ident = link["section"],link["target"],link["fragment"]
            if link not in before["links"] and link["section"] not in local and ident not in used:
                issue("additional_link",key,review=True,link=link)
        if after["facts"]!=before["facts"] and any(f not in before["facts"] for f in after["facts"]):
            issue("additional_fact",key,review=True)
        for h in sorted(set(before["sections"]) | set(after["sections"])):
            left, right = before["sections"].get(h),after["sections"].get(h)
            if left!=right and h not in local:
                issue("prose_changed",key,review=True,section=h,
                      before=(left or "")[:180],after=(right or "")[:180])
        if before["level"]=="source" and before!=after:
            issue("source_changed",key,review=True)
    scope = readers(old,changed)
    tasks = sorted(set(scope["tasks"]) | set(readers(new,added+[k for k in changed if k in new])["tasks"]))
    unready = [k for k in tasks if k not in new or not kb.assess_task(basis=[k])["ready"]]
    return dict(status="blocked" if problems else "needs_review" if pending else "preserved",
                domain=kb.domain,baseline=baseline["fingerprint"],changed=changed,added=added,
                checked_documents=len(old),checked_facts=sum(len(r["facts"]) for r in old.values()),
                transfers=moves, issues=problems, review=pending, affected_tasks=tasks, unready_tasks=unready,
                meaning="unverified",written=False)


def review_packet(kb, packet, baseline):
    """The host selects the baseline. No model argument can change it."""
    check(kb.entry and kb.entry["id"]=="KM-REVIEW" and kb.entry["domain"]=="knowledge-management",
          "only the review task accepts a saved baseline")
    check(packet.get("id")=="KM-REVIEW" and packet["readiness"]["ready"], "review task not ready")
    bind(kb)
    return {**packet, "preservation_check": audit(baseline,kb)}


def verify(root, baseline):
    from build import collect
    from knowledge import Knowledge
    check(isinstance(baseline,dict) and isinstance(baseline.get("domain"),str),"invalid baseline")
    return audit(baseline,Knowledge(domain=baseline["domain"],root=root,catalog=collect(root)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent)
    commands = parser.add_subparsers(dest="action",required=True)
    commands.add_parser("capture").add_argument("domain")
    commands.add_parser("check").add_argument("baseline",type=Path)
    args = parser.parse_args()
    try:
        if args.action=="capture":
            result = capture(args.root.resolve(),args.domain)
        else:
            result = verify(args.root.resolve(),json.loads(args.baseline.read_text("utf-8")))
    except (ValueError, OSError, KeyError, TypeError, AttributeError) as exc:
        print(json.dumps(dict(status="invalid",error=str(exc)),ensure_ascii=False))
        return 2
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return 0 if args.action=="capture" or result["status"]=="preserved" else 1


if __name__=="__main__":
    raise SystemExit(main())
