"""Check structured claims for the synthetic React2Shell exercises only.

No case IDs, free-text keyword matching, model calls, or operational verdicts.
"""
from evidence import check_request, form_value_range
from knowledge import require


VERDICTS = {
    "document_title": "false_positive",
    "prohibited_submission": "true_positive",
    "restoration_attempt": "true_positive",
    "missing_request": "inconclusive",
    "missing_contract": "inconclusive",
    "conflicting_evidence": "inconclusive",
    "format_error": "inconclusive",
}


def cited(report, reader, *fields):
    required = {f"{reader}.{key}" for key in fields}
    require(required <= set(report["fields"]), "missing_claim_fields")


def sources(report, *ids):
    require(set(ids) <= {chain[-1] for chain in report["paths"]}, "missing_claim_sources")


def check_conflicts(evidence, report):
    expected = report.get("conflicts", {})
    actual = {}
    for reader, row in evidence.items():
        if row["status"] != "conflict":
            continue
        issue = row["issue"]
        require(reader in expected, issue)
        require(expected[reader]["issue"] == issue, "conflict_issue_mismatch")
        actual[reader] = {"issue": issue, "fields": row["conflicting_fields"]}
    require(actual == expected, "conflict_fields_mismatch")


def check_scope(result, report, nodes):
    evidence = result["evidence"]
    event = evidence["read_event"]["data"]
    rule = result["knowledge"].get("rule_lookup", {})
    registry = evidence["lookup_rule_registry"]
    advisory = nodes["RSC-5"]
    mapping = "topic_only"
    if registry["status"] == "available":
        cited(report, "lookup_rule_registry", "full_id_verified", "cve")
        cited(report, "read_event", "reported_cve", "policy_version", "rule_ref")
        sources(report, "CF-1203")
        row = registry["data"]
        require(row["full_id_verified"] is True and
                row["cve"] == event["reported_cve"] == advisory["cve"], "registry_cve_mismatch")
        mapping = "registry"
    elif rule.get("status") == "matched":
        cited(report, "read_event", "vendor", "ruleset", "rule_ref")
        sources(report, "AWS-BASE")
        fact = rule["rule"]
        require(fact["fact"] in nodes and fact["group"] == event["ruleset"]
                and fact["waf_vendor"] == event["vendor"] and fact["signature"] == event["rule_ref"]
                and advisory["cve"] in fact["cves"], "public_rule_mismatch")
        mapping = "public_rule"
    require(report.get("rule_basis") == mapping, "rule_basis_mismatch")

    asset = evidence["read_asset_context"].get("data", {})
    impact = "unknown"
    if asset.get("rsc_support") is True:
        cited(report, "read_asset_context", "rsc_support")
        impact = "support_only"
        if (asset.get("package") in advisory["initial_packages"]
                and asset.get("version") in advisory["initial_versions"]):
            cited(report, "read_asset_context", "package", "version")
            sources(report, "REACT")
            impact = "initial_advisory"
    require(report.get("impact_basis") == impact, "impact_basis_mismatch")


def check_business_use(report, event, request, asset, contract):
    cited(report, "read_request_evidence", "text", "quote", "field", "span", "coverage", "match_rule")
    cited(report, "read_event", "match_location")
    cited(report, "read_asset_context", "policy", "principal_role", "exception", "release")
    sources(report, "REACT-SERVER")
    require(request["match_rule"] == event["rule_ref"] and request["field"] == event["match_location"]
            and request.get("format") == "plain_form", "unverified_field")
    require(form_value_range(request["text"], request["field"]) == request["span"],
            "incomplete_business_value")
    if not contract:
        return "missing_contract"
    cited(report, "read_asset_context", "route_contract")
    require(contract.get("input_field") == request["field"], "contract_field_mismatch")
    policy, role = asset["policy"], asset["principal_role"]
    require(role and policy.get("title_role") and policy.get("submission_role"), "missing_roles")
    require(role in (policy["title_role"], policy["submission_role"]), "unverified_role")
    if contract.get("use") == "title_storage":
        require(request["quote"] == contract.get("registered_title") and role == policy["title_role"],
                "unsupported_title_use")
        return "document_title"
    require(contract.get("use") == "operation_selection" and request["quote"] == policy.get("operation"),
            "unsupported_operation")
    require(role != policy["submission_role"], "role_permits_submission")
    require(asset.get("exception") is False, "exception_not_excluded")
    return "prohibited_submission"


def check_processing(report, request, contract, processing):
    cited(report, "read_request_evidence", "field", "coverage")
    cited(report, "read_asset_context", "route_contract")
    cited(report, "read_correlated_events", "origin", "environment", "stage", "observation", "target_outcome")
    return processing_basis(request, contract, processing)


def processing_basis(request, contract, processing):
    obs = processing["observation"]
    require(processing["environment"] == "isolated" and processing["stage"] == "argument_restoration"
            and processing["target_outcome"] == "미확인", "processing_scope_mismatch")
    require(contract.get("use") == "string_argument" and contract.get("input_field") == request["field"],
            "contract_field_mismatch")
    if obs.get("event") == "format_error":
        return "format_error"
    require(obs.get("event") == "operation_denied" and obs.get("field") == request["field"]
            and obs.get("control") == "string_only", "missing_independent_comparison")
    return "restoration_attempt"


def verify_claims(result, report, nodes):
    """Require the proposed basis, verdict and citations to agree with the available facts."""
    require("RSC-5" in nodes and "RSC-COMPARE" in nodes, "missing_rsc_context")
    evidence = result["evidence"]
    check_conflicts(evidence, report)
    check_scope(result, report, nodes)
    event = evidence["read_event"]["data"]
    request = evidence["read_request_evidence"]
    processing = evidence["read_correlated_events"]
    asset = evidence["read_asset_context"].get("data", {})
    contract = asset.get("route_contract")
    if request["status"] == "available":
        issue = check_request(event, request["data"])
        if issue:
            raise ValueError(issue["issue"])
    if request["status"] == "conflict" or processing["status"] == "conflict":
        cited(report, "read_event", "request_id")
        basis = "conflicting_evidence"
    elif request["status"] == "not_provided":
        cited(report, "read_event", "request_excerpt", "request_time", "store_id")
        cited(report, "read_collection_history", "collector_started_at")
        sources(report, "CF-LOG")
        history = evidence["read_collection_history"]
        require(history.get("next_lookup") and report.get("next_lookup") == history["next_lookup"],
                "collection_path_mismatch")
        if history["data"].get("backfill") is not None:
            cited(report, "read_collection_history", "backfill")
        basis = "missing_request"
    elif request["status"] != "available":
        raise ValueError("unverified_request")
    elif processing["status"] == "available":
        basis = check_processing(report, request["data"], contract or {}, processing["data"])
    else:
        basis = check_business_use(report, event, request["data"], asset, contract)
    require(report.get("decision_basis") == basis, "decision_basis_mismatch")
    require(report["verdict"] == VERDICTS[basis], "verdict_basis_mismatch")
