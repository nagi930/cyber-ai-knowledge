"""Host-owned risk signals for select-review. Signals can raise, never lower, review depth."""
import re

from taxonomy import check
from compound_review import active

IMPACTS = frozenset({"scope", "rights", "deadline", "calculation", "automation",
                     "rule_change", "many_users", "hard_to_reverse", "unknown"})
SIGNALS = {
    "rights": r"권한|자격|승인|의무|금지|허용|해야|할 수 (?:있|없)|\b(?:must|may|shall|authorized)\b",
    "scope": r"예외|제외|미만|이상|이하|초과|한해|경우|때만|이거나|또는|\b(?:except|unless|only if)\b",
    "deadline": r"시행|기산|마감|기한|유효|부터|까지|이내|이후|이전|[0-9]+\s*(?:년|월|일|시간|분)\b",
    "calculation": r"합산|합계|평균|나눈|분모|분자|집계|비율|산식|환산|\b(?:select|join|count|sum|avg)\b",
    "automation": r"자동 (?:실행|처리)|도구 권한|\bL[34]\b",
}


def options(policy, purpose, impacts):
    check(policy in ("paired", "selective", "always"), "unknown review policy")
    check(purpose in ("reference", "operation"), "invalid purpose")
    check(isinstance(impacts,(list,tuple)) and all(isinstance(x,str) and x in IMPACTS for x in impacts),
          "invalid impact signals")
    check(policy != "paired" or (purpose == "reference" and not impacts), "paired is for reference only")


def reasons(kb, packet, facts, purpose, impacts):
    flags = set(impacts)
    if active(packet, facts):
        flags.add('scope')
    if purpose == "operation":
        flags.add("operational_use")
    if len(packet["sources"]) > 1:
        flags.add("multiple_sources")
    if any(src["kind"] == "excerpt" for src in packet["sources"]):
        flags.add("excerpt")
    doc = packet["document"]
    if doc["id"]:
        row = kb.read(doc["id"])
        if row.get("level") in ("L3", "L4"):
            flags.add("rule_change")
        if row["type"] in ("query", "metric", "dataset"):
            flags.add("calculation")
        if "impact" not in kb.tools:
            flags.add("unknown")
        elif len(kb.call("impact", {"id":doc["id"]})["tasks"]) > 1:
            flags.add("many_users")
    if any(c["mode"] != "fact" for c in facts):
        flags.add("non_factual")
    if any(c["condition"] or c["exception"] for c in facts) and not repeats_subject(packet, facts):
        flags.add("scope")
    text = "\n".join(part["text"] for entry in [doc,*packet["sources"]]
                     for part in entry["units"].values())
    for flag, pattern in SIGNALS.items():
        if re.search(pattern, text, re.I):
            flags.add(flag)
    return sorted(flags)


def repeats_subject(packet, facts):
    """An exact, single factual record may repeat its subject as the only condition."""
    if len(facts) != 1 or len(packet["sources"]) != 1:
        return False
    fact = facts[0]
    if fact["mode"] != "fact" or fact["exception"] or len(fact["condition"]) != 1:
        return False
    c = fact["condition"][0]
    subject = fact["subject"]
    if c["quote"] != subject or c["source_quote"] != subject or subject not in fact["scope"]:
        return False
    doc = packet["document"]["units"]
    src = packet["sources"][0]["units"]
    if len(doc) != 1 or len(src) != 1 or doc["D1"]["text"] != src["S1.1"]["text"]:
        return False
    text = doc["D1"]["text"]
    return (text.startswith(subject) and not re.search(
        r"전용|경우|한정|대상|만(?:은|이|을|\s|[.!?]|$)|해당|[0-9]|한하|한해|빼고|때|조건|일부|마다|여부|자격|한도|이하|이상|초과|미만|only|except|unless", text, re.I))
