"""Read supplied evidence for one incident. No network, credentials or arbitrary keys."""
from copy import deepcopy
from datetime import datetime

from knowledge import require


# These are host-side capabilities. Knowledge and its public index never load events.
READERS = {
    "read_event": ("event", "현재 경보의 요청 참조, 발췌와 관측 범위를 읽는다."),
    "read_request_evidence": ("request", "연결된 원본의 범위와 의심 구간을 대조한다."),
    "lookup_rule_registry": ("registry", "당시 적용한 규칙 대장의 대응 기록을 읽는다."),
    "read_collection_history": ("collection", "이 저장소의 일치값 수집과 소급 적재 범위를 읽는다."),
    "read_asset_context": ("asset", "사건 시점에 확인한 배포와 기능 명세를 읽는다."),
    "read_correlated_events": ("processing", "같은 요청에 연결된 처리 단계의 증거를 읽는다."),
}
# A trusted host binds each record to a capture. A product ID alone is insufficient.
BINDING = ("capture_id", "request_id", "service", "request_time", "method", "path")
FIELDS = {
    "event": (*BINDING, "vendor", "ruleset", "rule_ref", "action", "store_id",
              "request_excerpt", "match_location", "policy_version"),
    "request": ("origin", "coverage", "field", "text", "span", "quote", "match_rule"),
    "registry": ("vendor", "ruleset", "rule_ref", "policy_version", "full_id_verified", "cve"),
    "collection": ("store_id", "field", "collector_started_at", "backfill", "scope_confirmed"),
    "asset": ("release", "route_contract", "rsc_support", "package", "version",
              "principal_role", "policy", "exception"),
    "processing": ("origin", "stage", "observation", "target_outcome"),
}


def timestamp(value):
    if not isinstance(value, str):
        return None
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    return dt if dt.utcoffset() is not None else None


def alignment(left, right, keys):
    """A missing join key can never count as a match, even on both sides."""
    missing = False
    for key in keys:
        pair = (left.get(key), right.get(key))
        if not all(isinstance(v, str) and v.strip() for v in pair):
            missing = True
        elif pair[0] != pair[1]:
            return "conflict"
    return "unverified" if missing else "available"


def collection_step(event, data):
    """Plan the next lookup only. Do not infer record existence or a verdict."""
    when = timestamp(event.get("request_time"))
    start = timestamp(data.get("collector_started_at"))
    if not when or not start or data.get("field") != "matched_value":
        return "confirm_scope"
    if when >= start:
        return "check_record"
    if data.get("backfill") is False:
        return "alternate_archive"
    if data.get("backfill") is True and data.get("scope_confirmed") is True:
        return "check_record"
    return "confirm_backfill"


def project(section, row):
    result = {}
    for key in FIELDS[section]:
        if key not in row:
            continue
        value = row[key]
        if key == "span":
            require(isinstance(value, list) and len(value) == 2
                    and all(type(n) is int for n in value), "invalid quote range")
        elif key in ("full_id_verified", "backfill", "scope_confirmed", "rsc_support"):
            require(value is None or type(value) is bool, "invalid observation flag")
        else:
            require(value is None or isinstance(value, str), "invalid observation type")
        result[key] = deepcopy(value)
    return result


class Incident:
    """Trusted host supplies a pre-authorized event and at most one record per kind."""

    def __init__(self, event, records):
        require(isinstance(event, dict) and isinstance(records, dict), "invalid incident")
        self._event = project("event", event)
        self._records = deepcopy(records)

    @staticmethod
    def tools():
        return [{"name": name, "description": description, "parameters": {
            "type": "object", "properties": {}, "required": [], "additionalProperties": False}}
            for name, (_, description) in READERS.items()]

    def call(self, name, arguments):
        require(name in READERS and arguments == {}, "expected a scoped reader without arguments")
        section = READERS[name][0]
        if section == "event":
            return {"status": "available", "data": deepcopy(self._event)}
        row = self._records.get(section)
        if row is None:
            return {"status": "not_provided"}
        require(isinstance(row, dict) and isinstance(row.get("binding", {}), dict), "invalid record")
        state = alignment(self._event, row.get("binding", {}), BINDING)
        if state != "available" or not timestamp(self._event.get("request_time")):
            return {"status": state if state == "conflict" else "unverified", "issue": "binding"}
        data = project(section, row)
        if section == "registry":
            state = alignment(self._event, data, ("vendor", "ruleset", "rule_ref", "policy_version"))
            if state == "available" and data.get("full_id_verified") is not True:
                state = "unverified"
        elif section == "collection":
            state = alignment(self._event, data, ("store_id",))
            if state == "available":
                return {"status": state, "data": data, "next_lookup": collection_step(self._event, data)}
        elif section == "request":
            text = data.get("text")
            if not text:
                return {"status": "unverified"}
            if "span" in data or "quote" in data:
                if "span" not in data or not data.get("quote"):
                    return {"status": "unverified"}
                start, end = data["span"]
                if not 0 <= start < end <= len(text) or text[start:end] != data["quote"]:
                    return {"status": "conflict", "issue": "quote_range"}
            if data.get("match_rule"):
                state = alignment(self._event, {"rule_ref": data["match_rule"]}, ("rule_ref",))
        if state != "available" or not any(v is not None and v != "" for v in data.values()):
            return {"status": state if state == "conflict" else "unverified"}
        return {"status": state, "data": data}

    def prefetch(self):
        return {name: self.call(name, {}) for name in READERS}
