"""Conservative comparison of validated readings, without rewriting the stored quotes."""
from collections import defaultdict
import re

from preservation import fingerprint
from condition_match import group_cases
from compound_review import active, compare_compound

EVIDENCE = ("mode", "source_ids", "condition", "exception")
CLOCK = re.compile(r"당일|즉시|이튿날|다음 날|[0-9]+\s*(?:분|시간|일|주|개월|년)\s*(?:안|이내|전|후)")
MEASURE = re.compile(r"(?:\d+|[한두세네다섯여섯일곱여덟아홉열]+)\s*(?:자리|개|명|건|회|대|일|시간|분|초|원|%)")


def same_value(a, b):
    short, long = sorted((c["value"].removesuffix(".") for c in (a, b)), key=len)
    if short == long:
        return True
    if a["mode"] == "fact" and MEASURE.fullmatch(short) and long in (short+"다", short+"이다"):
        return True
    # Explicit copula after a noun, abbreviation or measured value. Avoid stripping
    # arbitrary verb endings, negations or the last digit of a number.
    if a["mode"] == "fact" and long in (short+"이다", short+"다"):
        if (long == short+"이다" or re.fullmatch(r"[A-Z]{2,}|[0-9]+[가-힣]+", short)) and any(
                p["quote"].removesuffix(".").endswith(" " + long)
                and p["source_quote"].removesuffix(".").endswith(" " + long)
                for p in a["statement"]):
            return True
    # The full prefix must be independently present as both scope and condition.
    return any(long == p["quote"]+" "+short and p["quote"] == a["scope"] == b["scope"]
               for p in a["condition"])


def same_scope(a, b):
    if a["scope"] == b["scope"]:
        return True
    # Only the topic particle immediately before a quoted exclusion can vary.
    short, long = sorted((c["scope"] for c in (a, b)), key=len)
    if a["subject"] == b["subject"]:
        subject = a["subject"]
        if short == subject and long == "원자료에 명시된 " + subject:
            return True
        if short.startswith(subject+" ") and any(p["quote"] == subject for p in a["condition"]):
            if long in (subject+"은"+short[len(subject):], subject+"는"+short[len(subject):]):
                return True
    for p in a["exception"]:
        for m in re.finditer(r"([가-힣]+)(은|는) (?=제외)", long):
            if m.group() + "제외" in p["quote"] and long[:m.start(2)] + long[m.end(2):] == short:
                return True
    return False


def same_labels(a, b):
    if a["subject"] == b["subject"]:
        if a["property"] == b["property"]:
            return True
        # A redundant time label requires the same explicit time in both conclusions.
        short, long = sorted((a["property"], b["property"]), key=len)
        return (long == short+" 및 시기" and a["value"] == b["value"]
                and bool(CLOCK.search(a["value"])))
    # A possessed object may be named with the subject or with its action.
    base, detail = sorted((a, b), key=lambda c: len(c["subject"]))
    prefix = base["subject"] + "의 "
    obj = detail["subject"].removeprefix(prefix)
    return (detail["subject"].startswith(prefix) and bool(re.fullmatch("[가-힣A-Za-z]+", obj))
            and base["property"] == obj + " " + detail["property"]
            and all(c["value"].startswith((obj+"을 ", obj+"를 ")) for c in (a, b)))


def same_statement(a, b):
    if a["statement"] == b["statement"]:
        return True
    # One reader quoted the clause, the other the whole sentence. Every extra
    # token must already be a separately cited condition, in both original texts.
    if len(a["statement"]) != 1 or len(b["statement"]) != 1 or a["value"] != b["value"]:
        return False
    x, y = a["statement"][0], b["statement"][0]
    if (x["unit"], x["source_unit"]) != (y["unit"], y["source_unit"]):
        return False
    for key in ("quote", "source_quote"):
        left, right = sorted((p[key].removesuffix(".") for p in (x,y)), key=len)
        if left == right:
            continue
        if left != a["value"].removesuffix(".") or not right.endswith(" "+left):
            return False
        prefix = right[:-len(left)-1]
        parts = [p[key] for p in a["condition"]
                 if p["unit"] == x["unit"] and p["source_unit"] == x["source_unit"]]
        if not parts or any(prefix.count(part) != 1 for part in parts):
            return False
        parts.sort(key=prefix.index)
        pattern = " ".join(re.escape(part) + ("[은는]?" if part == a["subject"] else "") for part in parts)
        if not re.fullmatch(pattern,prefix):
            return False
    return True


def equivalent(a, b):
    return (all(a[k] == b[k] for k in EVIDENCE) and same_scope(a, b)
            and same_statement(a, b) and same_value(a, b) and same_labels(a, b))


def compare_readings(left, right, material=None):
    """Resolve complete cases first, then compare remaining claims one to one."""
    def index(facts):
        locations = defaultdict(list)
        for fact in facts:
            anchor = tuple(sorted({p["unit"] for p in fact["statement"]}))
            locations[anchor].append(fact)
        return locations

    # Check source logic even when both readings are byte-for-byte identical.
    if active(material, left + right):
        return compare_compound(left, right, material)
    left, right, wording = group_cases(left, right, material)
    a, b = index(left), index(right)
    conflicts = []
    for anchor in sorted(a.keys() | b.keys()):
        x, y = a[anchor], b[anchor]
        common = {fingerprint(c) for c in x} & {fingerprint(c) for c in y}
        x = [c for c in x if fingerprint(c) not in common]
        y = [c for c in y if fingerprint(c) not in common]
        if not x and not y:
            continue
        matches = [[j for j, other in enumerate(y) if equivalent(c, other)] for c in x]
        if (len(x) == len(y) and all(len(row) == 1 for row in matches)
                and len({row[0] for row in matches}) == len(y)):
            for c, row in zip(x, matches):
                other = y[row[0]]
                wording.append(dict(units=list(anchor), fields=[k for k in c if c[k] != other[k]]))
            continue
        fields = [k for k in x[0] if x[0][k] != y[0][k]] if len(x) == len(y) == 1 else ["claims"]
        conflicts.append(dict(code="disagreement", units=list(anchor), fields=fields, extract=x, verify=y))
    return conflicts, wording
