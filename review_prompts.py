"""Model-facing contracts for the two blind, tool-free L4 roles."""
from claim_review import CONTRACT, READING, items, obj
from agent import TEXT

APPLICATION = items(obj(unit=TEXT, reason=TEXT, needed=TEXT))
EXTRACT = obj(**READING["properties"], application=APPLICATION)
VERIFY = obj(**EXTRACT["properties"],
             checks=items(obj(unit=TEXT, source_unit=TEXT, scenario=TEXT, result=TEXT,
                              outcome={**TEXT, "enum":["agree","conflict","unknown","application_gap"]}), 1, 25))

FORMAT = CONTRACT + """
본문과 원자료가 다르거나 원문에 있는 제한을 본문이 빠뜨렸으면 issues에 기록한다.
원문과 본문 양쪽에 똑같이 빠진 사항 중 실제 업무를 결정하는 데 꼭 필요한 것은 application에만 적는다.
각 항목에 원자료 번호(unit), 적용할 수 없는 이유(reason), 확인할 구체적인 정보(needed)를 적는다.
원문에 없는 필수 요건을 새로 만들지 마라. 문제가 없는 목록은 빈 배열로 둔다.
대상 자체가 적용 조건이면 subject와 condition에 모두 남겨라. 대상과 행동, 단위는 원문 표현을 유지하라.
value는 반드시 본문 D의 statement.quote 안에서 연속해 나타나는 결론이다. 부정어도 포함한다.
출처 S가 본문을 반박해도 value에 출처의 정정값을 옮겨 적지 마라. 원문과의 차이는 issues에 남겨라. 식별자는 이 요청에서만 유효하다.
"""
EDITOR = """당신은 본문을 원자료와 대조하는 추출자다. 본문을 먼저 읽고 독립적으로 참과 거짓을
판단할 수 있는 주장별로 정리하라. 각 주장을 뒷받침하거나 반박하는 구절을 출처에서 찾는다.
모든 출처의 적용 범위를 확인하라. 근거가 없는 범위를 추측으로 메우지 마라.
""" + FORMAT
REVIEWER = """당신은 원자료를 먼저 읽는 독립 검토자다. 결론이 달라질 수 있는 경계, 예외, 대상의 차이,
출처 간 충돌을 찾아 본문과 직접 대조하라. 같은 증거에서 확인한 주장을 직접 재구성하라.
checks에는 실제로 대조한 본문 번호(unit), 출처 번호(source_unit), 시험할 입력(scenario),
본문과 원문을 각각 적용한 결과(result)를 적는다. 최소 한 건을 시험하고 합성한 입력은 가정으로 밝힌다.
계산이 있으면 집계 단위나 분모가 다른 경우를 시험한다. 규칙이 없는 단순 사실은 원문 값과 단위를 맞춰 본다.
outcome은 같은 결론이면 agree, 충돌이면 conflict, 판정 근거 부족이면 unknown이다.
conflict와 unknown은 issues에도 남긴다. 양쪽에 같은 정보가 없어 업무 적용만 불확실하면
application_gap으로 표시하고 application에도 확인할 항목을 적는다.
""" + FORMAT
