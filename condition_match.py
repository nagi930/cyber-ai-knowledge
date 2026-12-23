"""Compare readings by sufficient cases, keeping each condition tied to its evidence."""
from collections import Counter, defaultdict
from dataclasses import dataclass
import re


OR = re.compile(r"\s+(?:또는|혹은|OR|or)\s+")
AND = re.compile(r"\s+(?:그리고|및|AND|and)\s+")
UNSUPPORTED = re.compile(r"[(){}\[\];|&/]|(?:이거나|거나|내지)|\b(?:unless|except|xor)\b", re.I)
EXCLUDE = " / 제외 "
# Restrict equivalence to complete, positive statements of joint requirements.
JOINT = re.compile(r" (?:(두|세|네|[0-9]+) )?(?:(?:요건|조건)(?:을|이) )?모두 "
                   r"(?:갖춘|충족한|충족하면|충족하는 경우|필요한|만족한|만족하면)")
PARTICLE = re.compile(r"(?:은|는|에서(?:는)?|에(?:는)?|의 경우| 의 경우| 시)?")


class Unclear(ValueError):
    """The evidence cannot establish a unique pairing. Use ordinary comparison."""


def require(condition):
    if not condition:
        raise Unclear()


def clean(text):
    return text.strip().removesuffix(".").strip()


def branches(scope):
    main, sep, exclusion = scope.partition(EXCLUDE)
    require(not UNSUPPORTED.search(main) and EXCLUDE not in exclusion)
    require(not sep or clean(exclusion))
    options = [tuple(clean(w) for w in AND.split(phrase)) for phrase in OR.split(main)]
    require(1 <= len(options) <= 25)
    require(all(all(c) and len(c) == len(set(c)) for c in options))
    return options, clean(exclusion)


def simple_exception(scope, text, quote):
    """Only a standalone 'X은 제외한다' can be cited by its exact object alone."""
    _, sep, term = scope.partition(EXCLUDE)
    term = clean(term)
    sentence = clean(text)
    return bool(sep and term and EXCLUDE not in term and clean(quote) in (term, sentence)
                and sentence in (term + "은 제외한다", term + "는 제외한다")
                and sentence.count(term) == 1)


def joint_tail(text, count):
    match = JOINT.fullmatch(text)
    if not match or count < 2:
        return False
    number = match[1]
    return not number or {"두": "2", "세": "3", "네": "4"}.get(number, number) == str(count)


def pieces(quote, options):
    """Resolve a longer joint citation only when every required term appears."""
    text = clean(quote)
    if len(options) == 1:
        suffix = JOINT.search(text)
        if suffix and joint_tail(text[suffix.start():], len(options[0])):
            terms = AND.split(text[:suffix.start()])
            require(Counter(terms) == Counter(options[0]))
            return [terms]
    return [AND.split(part) for part in OR.split(text)]


def location(pair):
    return pair["unit"], pair["source_unit"]


@dataclass(frozen=True, order=True)
class Case:
    conditions: tuple
    statement: tuple
    exclusion: str
    exceptions: tuple


def expand(fact, units):
    options, exclusion = branches(fact["scope"])
    value = clean(fact["value"])
    require(value and fact["condition"] and fact["statement"])
    support, atoms, exceptions = set(), {}, []
    for p in fact["statement"]:
        pair = location(p)
        require(pair not in support)
        for k, field in zip(pair, ("quote", "source_quote")):
            text = clean(units[k])
            require(text.count(value) == 1 and text.endswith(" " + value))
            require(clean(p[field]) in (value, text))
        support.add(pair)

    for p in fact["condition"]:
        parts = pieces(p["quote"], options)
        require(parts == pieces(p["source_quote"], options))
        for clause in parts:
            require(any(set(clause) <= set(opt) for opt in options))
            for term in clause:
                require(term and term not in atoms)
                atoms[term] = location(p)
    require(set(atoms) == set().union(*options))

    for p in fact["exception"]:
        pair = location(p)
        require(all(simple_exception(fact["scope"], units[k], p[field])
                    for k, field in zip(pair, ("quote", "source_quote"))))
        exceptions.append(pair)
    require(bool(exclusion) == bool(exceptions) and len(exceptions) == len(set(exceptions)))

    assigned = set()
    for opt in options:
        # Each option retains its own conclusion, origin and exceptions. Never form
        # a Cartesian product of unrelated statements and supporting sources.
        anchors = {atoms[word] for word in opt}
        require(len(anchors) == 1 and anchors <= support)
        statement, = anchors
        assigned.add(statement)
        yield Case(tuple(sorted(opt)), statement, exclusion, tuple(sorted(exceptions)))
    require(assigned == support)


def verify_units(cases, value, units):
    """Check the entire prefix on BOTH sides, including terms outside short quotes."""
    per_unit = defaultdict(list)
    for case in cases:
        for key in case.statement:
            per_unit[key].append(case.conditions)
    for key, options in per_unit.items():
        prefix = clean(units[key])[:-len(value)-1]
        # A mixed expression in one sentence needs explicit precedence.
        require(len(options) == 1 or all(len(opt) == 1 for opt in options))
        terms = [word for opt in options for word in opt]
        require(len(terms) == len(set(terms)) and all(prefix.count(w) == 1 for w in terms))
        terms.sort(key=prefix.index)
        require(prefix.startswith(terms[0]))
        join = OR if len(options) > 1 else AND
        for left, right in zip(terms, terms[1:]):
            gap = prefix[prefix.index(left)+len(left):prefix.index(right)]
            require(join.fullmatch(gap))
        tail = prefix[prefix.index(terms[-1])+len(terms[-1]):]
        require(PARTICLE.fullmatch(tail) or (join is AND and joint_tail(tail, len(terms))))


def group_key(c):
    return c["subject"], c["property"], c["mode"], clean(c["value"])


def index(facts):
    result = defaultdict(list)
    for c in facts:
        result[group_key(c)].append(c)
    return result


def group_cases(left, right, material):
    """Only consume a complete, unique match. Unmatched groups keep the old checks."""
    if not material:
        return left, right, []
    units = {k: unit["text"] for doc in [material["document"], *material["sources"]]
             for k, unit in doc["units"].items()}
    source = {k: s["id"] for s in material["sources"] for k in s["units"]}
    a, b = index(left), index(right)
    done, notes = set(), []
    for key in sorted(a.keys() & b.keys()):
        x, y = a[key], b[key]
        if x == y or not all(c["condition"] for c in x+y):
            continue
        try:
            for c in x+y:
                require(set(c["source_ids"]) == {source[p["source_unit"]]
                        for role in ("statement", "condition", "exception") for p in c[role]})
            first, second = [Counter(case for c in group for case in expand(c, units))
                             for group in (x, y)]
            require(first == second and all(n == 1 for n in first.values()))
            verify_units(first, key[3], units)
        except (Unclear, KeyError):
            continue
        done.add(key)
        fields = [k for k in x[0] if any(c[k] != x[0][k] for c in x+y)]
        if len(x) != len(y):
            fields.append("claims")
        notes.append(dict(reason="same_cases", units=sorted({c.statement[0] for c in first}),
                          fields=fields, claims=[len(x), len(y)], subject=key[0], property=key[1],
                          mode=key[2], value=key[3],
                          cases=[dict(all_of=list(c.conditions), excluding=c.exclusion,
                                      exception_units=[list(p) for p in c.exceptions],
                                      statement=list(c.statement)) for c in sorted(first)]))
    return ([c for c in left if group_key(c) not in done],
            [c for c in right if group_key(c) not in done], notes)
