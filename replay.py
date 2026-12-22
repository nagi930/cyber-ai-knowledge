"""Replay public synthetic examples offline. Reference decisions are separate from inputs."""
import argparse
from copy import deepcopy
import json

from build import parse
from evidence import Incident
from knowledge import Knowledge, ROOT, require
from rsc_review import verify_claims


def cases(kb=None):
    kb = kb or Knowledge("triage")
    result = {}
    for path in sorted((ROOT / "examples/incidents").glob("*.md")):
        doc, _, _ = parse(path.read_text(encoding="utf-8"))
        require(doc["synthetic"] is True and doc["topic"] == "RSC", "expected synthetic RSC example")
        for key, changes in doc["variants"].items():
            require(key not in result and len(changes) <= 1, "bad variant")
            rows = deepcopy(doc["records"])
            for section, change in changes.items():
                require(section in rows and len(change) == 1, "change just one field")
                rows[section].update(change)
            incident = Incident(doc["event"], rows)
            result[key] = (incident, discover(kb, incident.call("read_event", {})["data"]))
    return result


def discover(kb, event):
    """Match only public names in dedicated event fields. Never search excerpts or private IDs."""
    vendor = event.get("vendor")
    require(vendor in kb.explore()["vendors"], "unregistered vendor")
    keys = {"waf_vendor": vendor}
    cve = event.get("reported_cve")
    if cve in kb.cves:
        keys["cve"] = cve
    match = kb.lookup_rule(vendor, event.get("rule_ref") or "", event.get("ruleset") or None)
    require(match["status"] != "group_mismatch", "rule_group_conflict")
    rule = match.get("rule")
    title = (event.get("alert_name") or "").strip().casefold()
    topics = [key for key, item in kb.topics.items() if item["title"].casefold() == title]
    if rule:
        keys["signature"] = rule["signature"]
        if event.get("ruleset") == rule["group"]:
            keys["group"] = rule["group"]
        elif event.get("ruleset"):
            raise ValueError("rule_group_conflict")
        if topics and kb.read(rule["fact"])["topic"] not in topics:
            raise ValueError("public_clue_conflict")
    elif len(topics) == 1:
        keys["signature"] = kb.topics[topics[0]]["title"]
    if topics and "cve" in keys and kb.cves[cve]["topic"] not in topics:
        raise ValueError("public_clue_conflict")
    return keys


def public_filters(kb, event, keys):
    """Allow only predeclared public terms. Never derive a query from a request body."""
    derived = discover(kb, event)
    require(keys is None or keys == derived, "public_clue_conflict")
    require("signature" in derived or "cve" in derived, "no_public_clue")
    return derived


def direct(kb, keys):
    """Follow the L4 procedure using individual tool calls for these unambiguous fixtures."""
    scope = {k: keys[k] for k in ("waf_vendor", "cve") if k in keys}
    choices = kb.call("explore_catalog", scope)["topics"]
    hit = {}
    if "signature" in keys:
        args = {k: keys[k] for k in ("waf_vendor", "signature", "group") if k in keys}
        hit = kb.call("lookup_rule", args)
    if hit.get("status") == "matched":
        scope["rule_id"] = hit["rule"]["fact"]
        candidates = {hit["entry_id"]}
    else:
        query = keys.get("cve") or keys["signature"]
        hits = kb.call("search_knowledge", {"query": query, "level": "L4"})["results"]
        candidates = {item["entry_id"] for item in hits}
    entries = [c["entry_id"] for c in choices if c["entry_id"] in candidates]
    require(len(entries) == 1, "no unique topic")
    root = kb.call("read_knowledge", {"id": entries[0]})
    route = kb.call("trace_basis", {"id": root["id"], **scope})
    sources = {}
    for sid in route["source_ids"]:
        if sid not in sources:
            for item in kb.call("read_source", {"id": sid})["records"]:
                sources[item["id"]] = item
    return {"routes": [route], "sources": list(sources.values()), "rule_lookup": hit}


def replay(kb, incident, lookup=None):
    require(kb.task == "triage", "expected triage")
    event = incident.call("read_event", {})["data"]
    keys = public_filters(kb, event, lookup)
    packet = kb.prefetch(**keys)
    require(packet["retrieval"] == "context_found" and not packet["tools"], "no unique context")
    manual = direct(kb, keys)
    require(all(packet.get(k, {}) == value for k, value in manual.items()), "knowledge mismatch")
    observations = incident.prefetch()
    require(all(incident.call(t["name"], {}) == observations[t["name"]] for t in incident.tools()),
            "evidence mismatch")
    return {"knowledge": packet, "evidence": observations}


def check_reference(result, report):
    """Check paths and the explicit premises of a synthetic editorial decision."""
    require(report["verdict"] in {"true_positive", "false_positive", "inconclusive"}
            and all(report.get(k) for k in ("reason", "server_impact", "rule_mapping", "follow_up")),
            "missing review dimension")
    route = result["knowledge"]["routes"][0]
    nodes = {n["id"]: n for n in route["nodes"]}
    for chain in report["paths"]:
        require(chain and chain[0] == route["root"], "wrong root")
        for parent, child in zip(chain, chain[1:]):
            require(parent in nodes and child in nodes[parent]["basis"] + nodes[parent]["source_ids"],
                    "missing citation edge")
        require(chain[-1] in route["source_ids"], "expected a cited source")
    require(report["paths"] and report["fields"], "missing evidence")
    verify_claims(result, report, nodes)
    for ref in report["fields"]:
        name, field = ref.split(".")
        row = result["evidence"][name]
        require(row["status"] == "available" and row["data"].get(field) is not None,
                "missing or excluded observation")
    for tool, expected in report.get("statuses", {}).items():
        require(result["evidence"][tool]["status"] == expected, "unexpected status")
    if "next_lookup" in report:
        require(result["evidence"]["read_collection_history"].get("next_lookup")
                == report["next_lookup"], "unexpected collection path")


def references():
    path = ROOT / "examples/incident-review.md"
    return parse(path.read_text(encoding="utf-8"))[0]["reviews"]


def main():
    kb = Knowledge("triage")
    examples = cases(kb)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=examples)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--discover", action="store_true", help="show public clues and topic discovery only")
    mode.add_argument("--full", action="store_true", help="include the prompt and public knowledge")
    mode.add_argument("--review", action="store_true", help="open the separate editorial reference")
    args = parser.parse_args()
    incident, keys = examples[args.case]
    if args.discover:
        packet = kb.prefetch(**keys)
        print(json.dumps({"public_filters": keys, "retrieval": packet["retrieval"],
                          "rule_status": packet.get("rule_lookup", {}).get("status"),
                          "entries": [r["root"] for r in packet["routes"]],
                          "choices": packet.get("choices", [])}, ensure_ascii=False, indent=2))
        return
    result = replay(kb, incident)
    if args.review:
        report = references()[args.case]
        try:
            check_reference(result, report)
        except ValueError as exc:
            parser.error(f"{args.case}: {exc}")
        output = {"editorial_reference": report}
    elif args.full:
        output = result
    else:
        k = result["knowledge"]
        route = k["routes"][0]
        output = {"root": route["root"], "rule_lookup": k.get("rule_lookup", {}).get("status"),
                  "retrieval": k["retrieval"], "knowledge_ids": [r["id"] for r in route["nodes"]],
                  "source_ids": route["source_ids"], "evidence": result["evidence"]}
    print(json.dumps(output, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
