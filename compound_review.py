"""Prove a bounded, explicit rule against its document and each original source.

Each alternative maps every required term to its evidence. Never form a cross-
product of unrelated source documents, or infer precedence for mixed operators.
"""
from collections import defaultdict
from dataclasses import dataclass
import re

from condition_match import EXCLUDE, clean, index, location

TOKEN = re.compile(r"(\(|\)|\s+(?:그리고|및|또는|혹은|AND|OR)\s+)", re.I)
JOIN = {"그리고": "and", "및": "and", "and": "and", "또는": "or", "혹은": "or", "or": "or"}
EXTRA = re.compile(r"(.+?)에는 (.+?)[이가] (?:(?:추가로 )?필요하다|필수다|필수이다)")
EXCEPTION = re.compile(r"(?:(.+?)에서 )?(.+?)[은는을를] 제외한다")
LIMIT = 25


class Unproven(ValueError):
    def __init__(self, reason, unit=None, **details):
        self.details = details
        self.reason, self.unit = reason, unit
        super().__init__(reason)


class AmbiguousJoin(Unproven):
    """Preserve disagreement diagnostics when two readings split an ambiguous join."""


def ensure(ok, reason, unit=None):
    if not ok:
        raise Unproven(reason, unit)


def nested(text):
    operators = {JOIN[s.strip().lower()] for s in TOKEN.findall(text) if s.strip() not in "()"}
    return len(operators) > 1 or bool(operators and ("(" in text or ")" in text))


def active(material, facts=()):
    if not material:
        return False
    if any(nested(fact["scope"]) for fact in facts):
        return True
    cited = {p["source_unit"] for c in facts for role in ("statement", "condition", "exception")
             for p in c[role]}
    targets = {c["subject"] + " " + c["property"] for c in facts}
    for row in [material["document"], *material["sources"]]:
        for unit, part in row["units"].items():
            text = clean(part["text"])
            extra = EXTRA.fullmatch(text)
            # A manual may contain unrelated requirements in a separate section.
            # Always retain explicit links, even when both readers ignored them.
            if (unit.startswith("S") and unit not in cited and len(row["units"]) > 1
                    and not any(text.startswith(label) for label in targets)
                    and not any(text.endswith(clean(c["value"])) for c in facts)):
                continue
            distributed = len(material["sources"]) > 1 or len(row["units"]) > 1
            if (nested(text) or "추가로 필요" in text or (distributed and extra)
                    or (len(material["sources"]) > 1 and "에서 " in text and "제외" in text)):
                return True
    return False


def combine(left, right, unit):
    """AND with a budget checked before constructing the product."""
    ensure(len(left) * len(right) <= LIMIT, "경우 수가 한도를 넘습니다", unit)
    result = []
    for a in left:
        for b in right:
            ensure(not a.keys() & b.keys(), "한 경우에 같은 필수 조건이 반복됩니다", unit)
            result.append({**a, **b})
    return result


def parse(text, unit="scope"):
    """Parse explicit AND/OR groups. Each level must use one connective."""
    tokens = [t.strip() for t in TOKEN.split(text) if t.strip()]
    ensure(0 < len(tokens) <= 160, "조건식 길이를 확인하세요", unit)
    pos = 0

    def group(depth):
        nonlocal pos
        ensure(depth <= 8, "괄호 깊이가 한도를 넘습니다", unit)
        result, op = [], None
        while True:
            ensure(pos < len(tokens), "연결어 뒤에 조건이 없습니다", unit)
            word = tokens[pos]
            pos += 1
            if word == "(":
                term = group(depth + 1)
                ensure(pos < len(tokens) and tokens[pos] == ")", "괄호가 닫히지 않았습니다", unit)
                pos += 1
            else:
                ensure(word != ")" and word.split()[0].lower() not in JOIN and
                       word.split()[-1].lower() not in JOIN and not re.search(
                    r"[&|/{}\[\];]|거나|내지|\b(?:xor|unless|except)\b", word, re.I),
                    "조건의 경계를 확인하세요", unit)
                term = [{word: unit}]
            if op == "and":
                result = combine(result, term, unit)
            else:
                ensure(len(result)+len(term) <= LIMIT, "경우 수가 한도를 넘습니다", unit)
                result.extend(term)
            if pos == len(tokens) or tokens[pos] == ")":
                return result
            next_op = JOIN.get(tokens[pos].lower())
            ensure(next_op, "조건 사이에 연결어가 없습니다", unit)
            if op not in (None, next_op):
                raise AmbiguousJoin("조건을 묶는 괄호가 필요합니다", unit)
            op = next_op
            pos += 1

    result = group(0)
    ensure(pos == len(tokens), "괄호가 맞지 않습니다", unit)
    unique(result, unit)
    return result


def unique(options, unit):
    seen = []
    for option in options:
        words = frozenset(option)
        ensure(not any(words <= old or old <= words for old in seen),
               "중복되거나 다른 경우를 포함하는 조건이 있습니다", unit)
        seen.append(words)


def prefix(sentence, value, unit):
    ensure(sentence.endswith(" " + value) and sentence.count(value) == 1,
           "조건과 결론의 경계를 확인하세요", unit)
    left = sentence[:-len(value)-1]
    for suffix in (" 조건을 충족한 경우", " 충족 시", " 시", "에서는", "에서", "은", "는"):
        if left.endswith(suffix):
            return left[:-len(suffix)]
    return left


def target(label, keys, unit):
    matches = [k for k in keys if k[0] + " " + k[1] == label]
    ensure(len(matches) == 1, "추가 조건이나 예외의 대상이 불분명합니다", unit)
    key, = matches
    subject, action, _, value = key
    verb = re.escape(subject) + r"[을를] " + re.escape(action)
    ensure(re.fullmatch(verb + r"(?:할 수 있다|할 수 없다|한다|해야 한다|해서는 안 된다)", value),
           "원문 결론에서 대상과 행위를 확인할 수 없습니다", unit)
    return key


@dataclass
class Rule:
    statement: str
    terms: dict
    exception: tuple


def reconstruct(units, keys):
    """Build cases independently on each side, before looking at claim scopes."""
    primary, required, exceptions = defaultdict(list), defaultdict(list), {}
    unnamed = set()
    for unit, text in units.items():
        extra, excluded = EXTRA.fullmatch(text), EXCEPTION.fullmatch(text)
        if extra:
            key = target(extra[1], keys, unit)
            required[key].append(parse(extra[2], unit))
        elif excluded:
            if excluded[1]:
                key = target(excluded[1], keys, unit)
            else:
                ensure(len(keys) == 1, "예외의 대상이 명시되지 않았습니다", unit)
                key, = keys
                unnamed.add(key)
                ensure(any(unit.startswith("D") or u.split(".")[0] == unit.split(".")[0]
                           for u, _ in primary[key]),
                       "예외의 대상이 명시되지 않았습니다", unit)
            ensure(key not in exceptions and len(parse(excluded[2], unit)) == 1 and
                   not TOKEN.search(excluded[2]), "복합 예외의 적용 범위를 확인하세요", unit)
            exceptions[key] = (excluded[2], unit)
        else:
            matches = [k for k in keys if text.endswith(" " + k[3])]
            ensure(len(matches) == 1, "결론과 연결되지 않은 구절이 있습니다", unit)
            key, = matches
            primary[key].append((unit, parse(prefix(text, key[3], unit), unit)))

    rules = {}
    for key in keys:
        ensure(primary[key], "직접 뒷받침하는 결론이 없습니다")
        ensure(key not in unnamed or len(primary[key]) == 1,
               "여러 문장 중 어느 경우에 해당하는 예외인지 확인하세요")
        cases = []
        for unit, choices in primary[key]:
            for extra in required[key]:
                choices = combine(choices, extra, unit)
            cases.extend(Rule(unit, terms, exceptions.get(key, ("", ""))) for terms in choices)
            ensure(len(cases) <= LIMIT, "경우 수가 한도를 넘습니다", unit)
        unique([case.terms for case in cases], cases[0].statement)
        rules[key] = {frozenset(c.terms): c for c in cases}
    return rules


BOUNDARY = re.compile(r"([^0-9]*)([0-9]+)([가-힣%]+) (미만|이하|초과|이상)([^0-9]*)")


def difference(document, sources):
    """Give a hypothetical input only when the changed terms support one."""
    doc, src = set().union(*document), set().union(*sources)
    shared = doc & src
    fixed, boundary = set(), ""
    if doc - src and src - doc:
        # Two threshold labels are not independent booleans. At the exact
        # boundary the inclusive predicate alone holds. Avoid invented values.
        if len(doc - src) != 1 or len(src - doc) != 1:
            return None
        left, right = next(iter(doc - src)), next(iter(src - doc))
        x, y = BOUNDARY.fullmatch(left), BOUNDARY.fullmatch(right)
        if not x or not y or any(x[i] != y[i] for i in (1, 2, 3, 5)):
            return None
        if {x[4], y[4]} not in ({"미만", "이하"}, {"초과", "이상"}):
            return None
        fixed = {left if x[4] in ("이하", "이상") else right}
        boundary = x[2] + x[3]
    for case in sorted(document.keys() | sources.keys(), key=lambda v: (len(v), sorted(v))):
        positive = (case & shared) | fixed if boundary else case
        d, s = (any(opt <= positive for opt in rules) for rules in (document, sources))
        if d != s:
            return dict(satisfied=sorted(positive), unsatisfied=sorted((doc | src) - positive),
                        boundary=boundary, document_applies=d, source_applies=s)
    return None


def link_cases(document, sources):
    if document.keys() != sources.keys():
        detail = dict(document_only=sorted(sorted(t) for t in document.keys() - sources.keys()),
                      source_only=sorted(sorted(t) for t in sources.keys() - document.keys()))
        if example := difference(document, sources):
            detail["counterexample"] = example
        detail["evidence"] = sorted({u for rules in (document, sources) for r in rules.values()
                                     for u in (r.statement, *r.terms.values())})
        raise Unproven("본문과 출처의 적용 조건이 다릅니다", **detail)
    traces = {}
    for terms, d in document.items():
        s = sources[terms]
        if d.exception[0] != s.exception[0]:
            raise Unproven("예외가 빠졌거나 대상이 다릅니다", s.exception[1] or d.exception[1],
                           document_exclusion=d.exception[0], source_exclusion=s.exception[0])
        traces[terms] = dict(all_of=sorted(terms), statement=[d.statement, s.statement],
                             condition_units={t: [d.terms[t], s.terms[t]] for t in sorted(terms)},
                             excluding=d.exception[0], exception_units=(
                                 [[d.exception[1], s.exception[1]]] if d.exception[0] else []))
    return traces


def prove_claims(facts, traces, units):
    used = set()
    for fact in facts:
        scope, sep, exclusion = fact["scope"].partition(EXCLUDE)
        options = parse(scope)
        expected = set()
        for branch in options:
            terms = frozenset(branch)
            ensure(terms in traces and terms not in used, "주장의 조건이 원문과 다르거나 중복됩니다")
            used.add(terms)
            case = traces[terms]
            ensure(bool(sep) == bool(case["excluding"]) and clean(exclusion) == case["excluding"],
                   "경우별 예외를 확인하세요")
            expected.add(("statement", *case["statement"], clean(fact["value"])))
            for word, pair in case["condition_units"].items():
                expected.add(("condition", *pair, word))
            for pair in case["exception_units"]:
                expected.add(("exception", *pair, case["excluding"]))
        missing = set(expected)
        for role in ("statement", "condition", "exception"):
            for p in fact[role]:
                pair = location(p)
                hits = {item for item in expected if item[:3] == (role, *pair)
                        and all(clean(p[field]) in (item[3], units[k]) and item[3] in units[k]
                                for field, k in zip(("quote", "source_quote"), pair))}
                ensure(len(hits) == 1 and hits <= missing, "인용 대상이나 근거 위치가 모호합니다", pair[0])
                missing -= hits
        ensure(not missing, "조건, 결론 또는 예외의 근거가 빠졌습니다")
    ensure(used == traces.keys(), "한쪽 해석에서 적용 경우가 빠졌습니다")


def compare_compound(left, right, material):
    a, b = index(left), index(right)
    docs = {k: clean(v["text"]) for k, v in material["document"]["units"].items()}
    src = {k: clean(v["text"]) for s in material["sources"] for k, v in s["units"].items()}
    ids = {k: s["id"] for s in material["sources"] for k in s["units"]}
    units = {**docs, **src}
    keys = sorted(a)
    try:
        ensure(keys and a.keys() == b.keys(), "대상, 행위, 권한 또는 결론이 다릅니다")
        for _, _, mode, value in keys:
            for ending, expected in (("할 수 있다", "permission"), ("해야 한다", "obligation"),
                                     ("해서는 안 된다", "prohibition")):
                if value.endswith(ending):
                    ensure(mode == expected, "원문과 해석의 허용, 의무 또는 금지가 다릅니다")
        document, sources = reconstruct(docs, keys), reconstruct(src, keys)
        notes = []
        for key in keys:
            traces = link_cases(document[key], sources[key])
            for group in (a[key], b[key]):
                for c in group:
                    ensure(set(c["source_ids"]) == {ids[p["source_unit"]]
                           for role in ("condition", "statement", "exception") for p in c[role]},
                           "출처 식별자가 다릅니다")
                prove_claims(group, traces, units)
            notes.append(dict(reason="compound_cases", claims=[len(a[key]), len(b[key])],
                              units=sorted({c["statement"][0] for c in traces.values()}),
                              subject=key[0], property=key[1], mode=key[2], value=key[3],
                              cases=list(traces.values()), fields=["scope", "condition", "statement"]))
        return [], notes
    except Unproven as exc:
        affected = exc.details.pop("evidence", [exc.unit] if exc.unit in units else [])
        if isinstance(exc, AmbiguousJoin) and left != right:
            return [dict(code="disagreement", reason=exc.reason, units=affected,
                         fields=["scope", "condition"], extract=left, verify=right)], []
        return [dict(code="unproven_rule", reason=exc.reason, units=affected,
                     fields=["scope", "condition", "exception"], **exc.details)], []
