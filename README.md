# Cyber AI Knowledge

WAF 경보를 분석하고, 답변을 평가하고, 학습 사례 후보를 고를 때 사용하는 공개 지식 저장소다. 에이전트는 **L4 업무 프롬프트**로 시작한다. 주제와 업무에 맞는 절차를 고른 뒤 판단 기준과 반례, 취약점 원리, 제품별 사실과 출처를 찾아간다.

**v0.1.0 검토안**  /  2026-12-22 자료 확인  /  React2Shell, SQL 삽입, XSS

[합성 경보 한 건을 세 업무에서 읽는 예시](examples/walkthrough.md)부터 살펴볼 수 있다. Python 3.10 이상에서 표준 라이브러리만으로 실행한다. 외부 네트워크, API 키, 모델, 별도 데이터베이스가 필요하지 않다.

## 시작할 업무 선택

| 업무 | 에이전트가 처음 읽는 프롬프트 | 탐색 후 작성할 결과 |
| --- | --- | --- |
| 경보 분석 | [triage](L4/triage.md) | 요청 판정, 원문 근거와 반대 근거, 부족한 자료 및 다음 조치 |
| 분석 결과 평가 | [evaluate](L4/evaluate.md) | 주장별 근거 일치 여부, 반례와 수정 제안 |
| 학습 사례 선정 | [select](L4/select.md) | 합성 사례의 선정 근거, 학습 과제, 제외 사유와 중복 검토 조건 |

`catalog.json`이 업무별 프롬프트 파일과 허용 도구를 지정한다. 실행 호스트가 업무를 먼저 고정한다. 모델은 현재 업무의 도구만 호출한다. 관제 에이전트의 도구에서는 평가 지침과 학습 선정 지침, 합성 비교 사례에 접근할 수 없다. 저장소 자체는 공개돼 있다.

## 한 건을 따라가기

예를 들어 AWS WAF의 `ReactJSRCE_BODY`가 기록됐지만 본문은 일부만 남은 경보를 살펴보자. 규칙이 어떤 취약점을 다루는지와 현재 요청을 공격 시도로 판단할 수 있는지는 다른 질문이다.

```mermaid
flowchart TD
  A["L4 경보 분석 프롬프트"] --> B["규칙 대조 또는 주제 검색"]
  B --> C["L4 RSC-10 증거 확보 절차"]
  C --> D["L3 RSC-8 판단 기준"]
  C --> E["L3 RSC-9 반례"]
  E --> D
  D --> F["L2 RSC-7 서버 요청 복원"]
  D --> G["L1 RSC-2 AWS 규칙"]
  F --> H["L1 RSC-5 영향 범위"]
  H --> I["React 공지"]
  G --> J["AWS WAF 문서"]
```

위 그림은 선택한 경로를 보여 준다. 전체 연결은 각 항목의 `basis`와 `source_ids`에서 확인한다. 여러 제품이 같은 취약점을 다루어도 실제 경보에 적용할 규칙과 수집 설정은 제품별로 확인한다.

## 지식 유형과 근거

| 계층 | 유형 | 항목 수 | 파일 |
| --- | --- | ---: | --- |
| L4 업무 지침 | 관제 절차, 평가 기준, 학습 사례 선정 | 9 | [주제별 지침](L4/procedures.json), [도구 정의](L4/tools.json) |
| L3 판단 기준 | 판단 기준, 반례 | 6 | [판단과 예외](L3/criteria.json) |
| L2 취약점 원리 | 요청이 처리되는 과정과 영향 조건 | 3 | [원리](L2/mechanisms.json) |
| L1 관측 사실 | 규칙 식별, 수집 범위, 변경 이력, 영향 범위 | 11 | [사실](L1/facts.json), [규칙 5개](L1/rules.json), [출처 17건](L1/sources.json) |

L1과 L2는 공개 자료 요약이다. L3과 L4는 검토를 위해 작성한 제안이다. 프롬프트 3종과 도구 정의 6종, [합성 사례 3쌍](examples/pairs.json)은 위 29건과 별도로 관리한다. 이 저장소에 실제 고객 요청이나 분석가의 과거 판정은 포함하지 않는다.

## 직접 탐색

아래 명령은 한 번에 하나씩 실행할 수 있다. 기본 업무는 `triage`다. `--task evaluate` 또는 `--task select`를 각 명령의 끝에 붙이면 같은 주제에서도 시작 지침이 달라진다.

```bash
python3 knowledge.py start
python3 knowledge.py call lookup_rule '{"waf_vendor":"AWS WAF","signature":"ReactJSRCE_BODY","group":"AWSManagedRulesKnownBadInputsRuleSet"}'
python3 knowledge.py call search_knowledge '{"query":"CVE-2025-55182","level":"L4"}'
python3 knowledge.py call read_knowledge '{"id":"RSC-10"}'
python3 knowledge.py call trace_basis '{"id":"RSC-10"}'
python3 knowledge.py call read_source '{"id":"REACT"}'
python3 knowledge.py call read_example_pair '{"topic":"RSC"}' --task evaluate
```

| 도구 | 입력과 반환값 |
| --- | --- |
| `lookup_rule` | 벤더와 규칙명, 선택한 그룹을 대조한다. 그룹이 없으면 후보만 표시한다. |
| `search_knowledge` | 공개 용어, CVE, CWE, 규칙명, 본문을 검색한다. `topic`, `level`, `kind`로 좁히고 빈 객체로 주제를 나열한다. |
| `read_knowledge` | 선택한 ID의 본문, 유형, 연결된 지식과 출처를 반환한다. |
| `trace_basis` | 하위 근거를 따라가며 중복 항목을 한 번만 반환한다. 각 항목의 `basis`에 원래 연결이 남는다. |
| `read_source` | 출처의 발행처, 확인일, URL, 요약과 후속 정정을 읽는다. |
| `read_example_pair` | 평가와 학습 사례 선정에서만 한 조건이 다른 합성 사례 쌍을 확인한다. |

에이전트 호스트에서는 `Knowledge("triage").start()`의 `system`을 첫 시스템 메시지로 사용한다. `tools`에 있는 함수 이름, 설명, 인수 JSON Schema를 호스트의 도구 형식에 맞춰 등록한다. 같은 인스턴스의 `call(name, arguments)`에 명령 이름과 인수 객체를 넘겨 결과를 돌려준다. 명령 이름을 셸이나 임의의 Python 식으로 실행하지 않는다. 호스트가 모델 호출, 출력 검증과 접근 통제를 담당한다.

## Worker 사전 조회

모델 도구 호출을 지원하지 않는 경우에도 같은 지식을 조회할 수 있다.

```bash
python3 knowledge.py prefetch '{"waf_vendor":"AWS WAF","signature":"SQLi_BODY","group":"AWSManagedRulesSQLiRuleSet"}'
python3 knowledge.py prefetch '{"query":"CVE-2025-55182"}' --task evaluate
python3 knowledge.py prefetch '{"topic":"XSS"}' --task select
```

```python
from knowledge import Knowledge

kb = Knowledge("triage")
packet = kb.prefetch(topic="RSC")
assert packet["tools"] == []
if packet["retrieval"] == "context_found":
    print(packet["routes"][0]["root"])  # RSC-10
```

호스트는 `system`을 먼저 적용하고 `routes`와 `sources`를 참조 자료로 구분해 전달한다. 평가와 사례 선정에는 `example`이 추가된다. 검색 인수에는 공개 용어만 사용한다. 운영 요청과 쿠키는 이 저장소와 조회 인수에 넣지 않는다.

후보 주제가 없으면 `no_match`, 복수이면 `ambiguous`와 후보 목록을 반환한다. 조회 결과는 판정을 자동 할당하지 않는다. 그룹 불일치 또는 미등록 규칙에서 주제 검색이 성공해도 기존 `rule_lookup` 상태를 보존한다.

## WAF AI Console에서 검토하기

[대상 콘솔의 시그니처 설명집 계약](https://github.com/nagix999/waf-ai-console/blob/7ae10c32ae3080a4365b00b98ce3c61be3e838db/backend/app/data/signature_explanations.md)에 맞춘 [설명집 후보](examples/console-catalog.json)를 제공한다. AWS WAF 벤더 키와 시그니처 이름은 실제 수집 형식과 대조해야 한다. Cloudflare 공지의 ID 끝자리는 정확 매칭에 쓰지 않는다.

설명집은 탐지 범위와 한계를 전달한다. 세 업무의 프롬프트와 탐색 기능은 별도 호스트에서 사용하는 인터페이스다. 콘솔에서 이 저장소를 자동으로 읽으려면 worker 연결과 별도 검증이 필요하다. 이 예시는 콘솔의 코드, 모델, DB, 운영 설정을 변경하지 않는다.

## 새 지식 추가와 검증

1. [출처 대장](L1/sources.json)에 공개 문서의 ID, URL, 발행처, 확인한 내용과 문서 날짜를 기록한다. 수시로 수정되는 문서는 확인일을 기록한다. 후속 정정은 `superseded_by`로 연결한다. 개별 확인 시점이 다르면 해당 레코드에 확인일을 추가하고 전체 확인일은 전수 확인한 경우에만 바꾼다.
2. L1 사실과 L2 원리에 `source_ids`를 넣는다. L3의 판단 기준과 반례를 `basis`로 연결한다. 공개 문서 요약은 `public_summary`, 자체 제안은 `proposed`로 표시한다.
3. 새 주제는 [카탈로그](catalog.json)에 별칭과 함께 등록한다. 업무마다 L4 시작 항목 하나와 L3에서 L1까지의 경로를 만들고, 비교 사례는 별도의 합성 자료로 작성한다.
4. 규칙을 추가할 때는 [규칙 목록](L1/rules.json)과 [설명집 예시](examples/console-catalog.json)를 함께 대조한다. 검토할 때는 코드와 자료를 같은 Git 커밋에 고정한다.

```bash
python3 knowledge.py check
python3 -m unittest discover -s tests -v
```

검사는 참조 누락, 순환, 중복 ID, 업무 간 자료 분리, 규칙 대조와 두 탐색 방식의 결과를 확인한다. 모델이 실제 사건을 얼마나 정확하게 판정하는지는 별도의 검증이 필요하다.
