"""Compare public evidence for synthetic RSC cases. No device interaction or payload execution."""
import argparse
from copy import deepcopy
import json

from build import parse
from evidence import Incident
from knowledge import Knowledge, ROOT, require
from replay import replay
from rsc_review import processing_basis

VARIANTS = ("X1", "X2", "X3", "X0")
LABELS = {
    "signature": "공개 규칙 일치", "announcement": "전용 배포 공지",
    "analysis": "취약점 해설", "report_rsc": "보고서 전용 패턴",
    "report_generic": "보고서 범용 패턴", "unverified": "대응 미확인",
}


def read_example(name):
    doc, _, _ = parse((ROOT / "examples" / name).read_text(encoding="utf-8"))
    require(doc["synthetic"] is True and doc["topic"] == "RSC", "expected synthetic RSC")
    return doc


def fixture(profile, config, template, variant):
    """Keep the common evidence. Do not inherit any provider-specific labels."""
    require(variant in VARIANTS, "unknown comparison case")
    event = {k: template["event"][k] for k in
             ("request_id", "service", "method", "path", "action", "request_excerpt", "match_location")}
    event.update(capture_id=config["group_id"], request_time=config["request_time"],
                 reported_cve=config["reported_cve"], vendor=profile["vendor"])
    event.update({k: profile[k] for k in ("rule_ref", "ruleset") if k in profile})
    rows = deepcopy(template["records"])
    if variant == "X0":
        del rows["processing"]
    else:
        for name, changes in template["variants"][variant].items():
            rows[name].update(deepcopy(changes))
    for row in rows.values():
        row["binding"].update(request_time=event["request_time"], capture_id=event["capture_id"])
    return Incident(event, rows)


def public_basis(profile, packet, nodes):
    """Classify the public reference only. A report ID is never a device signature."""
    hit = packet.get("rule_lookup", {})
    if hit.get("status") == "matched" and hit["rule"]["group"] == profile["product"]:
        return "signature", hit["rule"]["fact"]
    if profile["product"] == "WEBFRONT-K" and "RSC-PIO-NOTICE" in nodes:
        return "announcement", "RSC-PIO-NOTICE"
    if profile["product"] == "WAPPLES" and "RSC-PENTA-TOPIC" in nodes:
        return "analysis", "RSC-PENTA-TOPIC"
    for item in nodes.values():
        if item.get("pattern_id") and item["pattern_id"] == profile.get("report_pattern"):
            return "report_" + item["pattern_scope"], item["id"]
    return "unverified", None


def assess(result, profile):
    packet, evidence = result["knowledge"], result["evidence"]
    nodes = {row["id"]: row for row in packet["routes"][0]["nodes"]}
    event = evidence["read_event"]["data"]
    require(event["vendor"] == profile["vendor"] and
            all(n.get("waf_vendor", event["vendor"]) == event["vendor"] for n in nodes.values()),
            "vendor scope mismatch")
    kind, ref = public_basis(profile, packet, nodes)
    request = evidence["read_request_evidence"]
    asset = evidence["read_asset_context"].get("data", {})
    advisory = nodes["RSC-5"]
    exposure = (asset.get("rsc_support") is True and asset.get("package") in advisory["initial_packages"]
                and asset.get("version") in advisory["initial_versions"])
    processing = evidence["read_correlated_events"]
    reason = "insufficient_evidence"
    if processing["status"] == "conflict":
        reason = "conflicting_evidence"
    elif processing["status"] == "not_provided":
        reason = "missing_processing"
    elif request["status"] == processing["status"] == "available":
        data = processing["data"]
        if (data.get("observation") and data.get("origin") and request["data"].get("field")
                and asset.get("route_contract") and data.get("stage") and data.get("environment")
                and data.get("target_outcome")):
            try:
                reason = processing_basis(request["data"], asset["route_contract"], data)
            except ValueError:
                # A missing control or a field mismatch cannot support an attempt.
                reason = "insufficient_evidence"
    require(evidence["lookup_rule_registry"]["status"] == "not_provided",
            "comparison excludes local registries")
    return {"vendor": event["vendor"], "product": profile["product"], "public_basis": kind,
            "basis_id": ref, "reason": reason, "action": event["action"],
            "request": "시도 근거 있음" if reason == "restoration_attempt" else "판단 보류",
            "asset": "최초 공지 조건 일치" if exposure else "영향 조건 미확인",
            "local_rule": "미확인", "production_execution": "미확인"}


def compare(variants=VARIANTS):
    kb = Knowledge("triage")
    config, template = read_example("vendors.md"), read_example("incidents/WAF-031.md")
    for variant in variants:
        for key, profile in config["profiles"].items():
            result = replay(kb, fixture(profile, config, template, variant))
            yield {"case": variant, "key": key, **assess(result, profile)}, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", choices=VARIANTS)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    rows = [row for row, _ in compare([args.case] if args.case else VARIANTS)]
    if args.json:
        print(json.dumps(rows, indent=2, ensure_ascii=False))
    else:
        print("합성 비교 / 사례 | 제품 | 공개 근거 | 요청 | 운영 실행")
        for row in rows:
            print(" | ".join((row["case"], row["product"], LABELS[row["public_basis"]],
                              row["request"], row["production_execution"])))
