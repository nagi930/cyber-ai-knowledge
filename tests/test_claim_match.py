from copy import deepcopy
import json
from pathlib import Path
import unittest

from claim_match import compare_readings
from claim_review import inspect_reading, units, missing_limits

ARCHIVE = Path(__file__).parent / "review_policy" / "archive.jsonl"


def archived():
    for line in ARCHIVE.read_text().splitlines():
        r = json.loads(line)
        packet = dict(document=dict(units=units(r["document"],"D")),
                      sources=[dict(id=f"SRC-P{r['id']}-{j}",units=units(text,f"S{j}."))
                               for j,text in enumerate(r["sources"],1)])
        yield r, packet, [inspect_reading(packet,r["readings"][name]) for name in ("extract","verify")]


class ClaimMatch(unittest.TestCase):
    def test_all_unchanged_readings(self):
        lifted, remaining, unsafe = [], [], []
        for r,packet,(a,b) in archived():
            blocked, notes = compare_readings(a,b)
            self.assertEqual(bool(blocked),bool(compare_readings(b,a)[0]))
            hold = bool(blocked or any(d['issues'] for d in r['readings'].values())
                        or list(missing_limits(packet,a)) or list(missing_limits(packet,b)))
            if not hold and r['defect']:
                unsafe.append(r['id'])
            if hold and not r['defect']:
                remaining.append(r['id'])
            if not hold and r["original"]=="needs_review":
                self.assertTrue(notes)
                lifted.append(r['id'])
        self.assertEqual(unsafe, [])
        self.assertEqual(lifted, ["04","10","12","13","15"])
        self.assertEqual(remaining, ["19","21","23"])

    def test_equal_quotes_cannot_override_changed_meaning(self):
        for r,_,(a,b) in archived():
            if r['id'] not in ("04","10","12","13","15"):
                continue
            for key, value in [('value','일곱 자리'),('value','여섯 시간'),('value','하지 않는다'),
                               ('value','100.5'),('subject','승인자'),('property','면제'),
                               ('scope','모든 대상'),('scope','10명 이하'),('scope','조건 A 또는 B'),
                               ('mode','prohibition'),('source_ids',['OTHER'])]:
                with self.subTest(case=r['id'],field=key,value=value):
                    changed = deepcopy(b)
                    changed[0][key] = value
                    self.assertTrue(compare_readings(a,changed)[0])
            for role in ('statement','condition','exception'):
                if b[0][role]:
                    changed = deepcopy(b)
                    changed[0][role][0]['source_unit']='S9.9'
                    self.assertTrue(compare_readings(a,changed)[0])
                    changed[0][role]=[]
                    self.assertTrue(compare_readings(a,changed)[0])

    def test_two_claims_same_line_and_no_permissive_rewrite(self):
        _,_,(a,_) = next(archived())
        x=a[0]
        y=dict(x,subject="다른 대상")
        self.assertEqual(compare_readings([x,y],[y,x]),([],[]))
        self.assertTrue(compare_readings([x,y],[x])[0])
        for one,two in [('10일','1일'), ('10일','10월'), ('이상','초과'),
                        ('허용한다','허용하지 않는다'), ('1.2','12'), ('담당자만','담당자')]:
            self.assertTrue(compare_readings([dict(x,value=one)],[dict(x,value=two)])[0])
