"""Render one public synthetic input for editorial review. No answers or network calls."""
import argparse
import json

from build import parse
from knowledge import ROOT, require


def expand(path):
    meta, _, _ = parse((ROOT / path).read_text(encoding="utf-8"))
    field = meta["variant_field"]
    fixed = meta["fixed"]
    variants = meta["variants"]
    require(meta["synthetic"] is True and meta["id"] == meta["group_id"], "synthetic pair required")
    require(field not in fixed and len(variants) == 2 and variants[0] != variants[1],
            "invalid comparison")
    return [{**fixed, field: value} for value in variants]


def omit(row, key):
    result = row.copy()
    del result[key]
    return result


def cases():
    early, late = expand("examples/pairs/RSC.md")
    quote, fetch = expand("examples/pairs/SSRF.md")
    cover, citation = expand("authoring/transfer.md")
    return {
        "R1": early,
        "R2": late,
        "R3": omit(early, "backfill"),
        "R4": {**early, "backfill": True},
        "S1": quote,
        "S2": fetch,
        "S3": omit(fetch, "processing"),
        "S4": {**fetch, "processing": {"기록 A": quote["processing"],
                                    "기록 B": fetch["processing"],
                                    "적용 이력": "같은 시점의 상충하는 명세로 배포본 미확인"}},
        "S5": {**fetch, "approved_hosts": [*fetch["approved_hosts"], "images.example"]},
        "T1": cover,
        "T2": citation,
    }


def main():
    items = cases()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=items)
    args = parser.parse_args()
    print(json.dumps(items[args.case], ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
