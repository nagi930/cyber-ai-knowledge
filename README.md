---
id: README
type: 사용 안내
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# Cyber AI Knowledge

**[공격 유형, CVE, WAF 제품별로 지식 찾아보기](INDEX.md)**  /  [한 사건을 세 업무에서 읽는 방법](examples/walkthrough.md)  /  [L1부터 L4까지 지식 작성 지침](AUTHORING.md)

WAF 경보를 분석하고, 답변을 평가하고, 학습 사례 후보를 고르는 에이전트를 위한 공개 지식 저장소다. **지식 한 건은 YAML 프론트매터로 시작하는 Markdown 파일 하나**로 관리한다. JSON은 이 원본에서 만든 검색용 자료와 콘솔용 설명집이다.

**v0.2.0 검토안**  /  2026-12-22 확인  /  공개 출처 44건  /  7개 주제  /  11개 CVE  /  46개 규칙

새 지식을 쓰기 전 [계층별 작성법](AUTHORING.md)과 [React2Shell 작성 예시](authoring/react2shell.md)를 읽는다. 기존 초안의 품질은 [반례와 검토 기준](authoring/review.md)으로 점검한다.

## 무엇부터 찾을까

| 알고 있는 단서 | 시작할 곳 | 확인할 내용 |
| --- | --- | --- |
| 공격 유형 | [SSRF 기준](L3/SSRF-DECIDE.md), [경로 탐색 반례](L3/PATH-EXCEPT.md), [업로드 원리](L2/UPLOAD-MECH.md) | 같은 입력이 어떤 상황에서 정상일 수 있는가 |
| 취약점 번호 | [CVE-2024-53677](L1/cve/CVE-2024-53677.md) | 어떤 제품과 처리 방식이 영향을 받는가 |
| 제품과 규칙 | [AWS WAF 20건](L1/rules/aws), [Cloudflare 7건](L1/rules/cloudflare), [F5 9건](L1/rules/f5), [OWASP CRS 10건](L1/rules/crs) | 어떤 입력을 검사했는가. 공지에 특정 CVE와의 연결이 명시됐는가 |

예를 들어 [F5 시그니처 200104768](L1/rules/f5/F5-200104768.md)과 [200004450](L1/rules/f5/F5-200004450.md)은 같은 [공식 대응 문서](sources/F5-JNDI.md)에 등장한다. 전자는 특정 JNDI 시그니처이고 후자는 범용이다. 두 규칙 모두 같은 주제에서 찾을 수 있지만 CVE-2021-44228의 직접 연결에 범용 규칙을 넣지 않았다.

Python 3.10 이상에서 아래 명령을 실행하면 공개 자료를 오프라인으로 탐색한다. 이미 생성된 자료를 읽는 데에는 표준 라이브러리만 필요하다.

```bash
python3 knowledge.py call explore_catalog '{"topic":"PATH"}'
python3 knowledge.py call explore_catalog '{"cve":"CVE-2021-44228","waf_vendor":"F5"}'
python3 knowledge.py call explore_catalog '{"waf_vendor":"OWASP CRS","topic":"XSS"}'
```

`explore_catalog`의 `rules`는 검색 조건과 일치한 규칙이다. CVE를 지정하면 공급사 자료에 대응이 명시된 규칙만 남는다. `references`는 제품 참고 문서이며, 부분 ID와 여러 규칙을 묶은 공지도 여기에 포함된다. 특정 CVE의 규칙 수가 0이면 이 저장소에 직접 연결한 항목이 없다는 뜻이다.

## 시작할 업무 선택

| 업무 | 에이전트가 처음 읽는 프롬프트 | 탐색 후 작성할 결과 |
| --- | --- | --- |
| 경보 분석 | [triage](L4/triage.md) | 요청 판정, 원문 근거와 반대 근거, 부족한 자료 및 다음 조치 |
| 분석 결과 평가 | [evaluate](L4/evaluate.md) | 주장별 근거 일치 여부, 반례와 수정 제안 |
| 학습 사례 선정 | [select](L4/select.md) | 합성 사례의 선정 근거, 학습 과제, 제외 사유와 중복 검토 조건 |

세 프롬프트의 프론트매터에서 허용 도구를 지정한다. 모델이 처음 읽는 `system`에는 프론트매터를 제외한 업무 지침 본문이 들어간다. 실행 호스트가 업무를 먼저 고정한다. 모델은 현재 업무의 도구만 호출한다. 관제 에이전트의 도구에서는 평가 지침과 학습 선정 지침, 합성 비교 사례에 접근할 수 없다. 저장소 자체는 공개돼 있다.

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

| 계층 | 유형 | 항목 수 | 원본 |
| --- | --- | ---: | --- |
| L4 업무 지침 | 주제별 관제 절차, 평가 기준, 학습 사례 선정 | 21 | [경보 분석](L4/triage), [결과 평가](L4/evaluate), [사례 선정](L4/select) |
| L3 판단 기준 | 판단 기준과 반례 | 14 | [판단과 예외](L3) |
| L2 취약점 원리 | 입력을 처리하는 과정과 영향 조건 | 7 | [원리](L2) |
| L1 관측 사실 | 제품 규칙, 취약점 공지, 영향 범위, 수집 조건과 변경 이력 | 75 | [규칙](L1/rules), [CVE](L1/cve), [기타 사실](L1/facts) |

L1과 L2는 공개 자료의 요약이다. L3과 L4는 검토용 제안이다. 위 117건 외에 [출처](sources) 44건, L4 시작 프롬프트 3종, [읽기 전용 도구](L4/tools.json) 7종, [합성 사례](examples/pairs) 7쌍이 있다. 실제 고객 요청이나 분석가의 과거 판정은 포함하지 않는다.

## 직접 탐색

아래 명령은 한 번에 하나씩 실행할 수 있다. 기본 업무는 `triage`다. `--task evaluate` 또는 `--task select`를 각 명령의 끝에 붙이면 같은 주제에서도 시작 지침이 달라진다.

```bash
python3 knowledge.py start
python3 knowledge.py call lookup_rule '{"waf_vendor":"AWS WAF","signature":"ReactJSRCE_BODY","group":"AWSManagedRulesKnownBadInputsRuleSet"}'
python3 knowledge.py call search_knowledge '{"query":"CVE-2025-55182","level":"L4"}'
python3 knowledge.py call read_knowledge '{"id":"RSC-10"}'
python3 knowledge.py call trace_basis '{"id":"RSC-10","rule_id":"AWS-RSC-BODY"}'
python3 knowledge.py call read_source '{"id":"REACT"}'
python3 knowledge.py call read_example_pair '{"topic":"RSC"}' --task evaluate
```

| 도구 | 입력과 반환값 |
| --- | --- |
| `explore_catalog` | 공격 유형, CVE와 WAF 제품을 조합한다. 빈 객체로 등록된 선택지를 확인한다. |
| `lookup_rule` | 벤더와 규칙명, 선택한 그룹을 대조한다. 그룹이 없으면 후보만 표시한다. |
| `search_knowledge` | 공개 용어, CVE, CWE, 규칙명, 본문을 검색한다. `topic`, `level`, `kind`로 좁히고 빈 객체로 주제를 나열한다. |
| `read_knowledge` | 선택한 ID의 본문, 유형, 연결된 지식과 출처를 반환한다. |
| `trace_basis` | 하위 근거를 따라가며 중복 항목을 한 번만 반환한다. `rule_id`, `waf_vendor`, `cve`로 좁히면 그 범위 안의 연결만 `basis`에 남긴다. |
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

규칙과 CVE가 직접 연결되지 않으면 `unverified_mapping`을 반환한다. 후보 주제가 없으면 `no_match`, 복수이면 `ambiguous`와 후보 목록을 반환한다. 조회 결과는 판정을 자동 할당하지 않는다. 그룹 불일치 또는 미등록 규칙에서 주제 검색이 성공해도 기존 `rule_lookup` 상태를 보존한다.

## WAF AI Console에서 검토하기

[대상 콘솔의 시그니처 설명집 계약](https://github.com/nagix999/waf-ai-console/blob/7ae10c32ae3080a4365b00b98ce3c61be3e838db/backend/app/data/signature_explanations.md)에 맞춘 [설명집 후보](examples/console-catalog.json)를 제공한다. 네 제품 및 규칙 집합의 벤더 키, 규칙 이름, 그룹과 판본은 실제 수집 형식과 대조해야 한다. 특히 Cloudflare 레거시 ID는 해당 형식의 과거 기록에만 사용한다. Cloudflare 공지의 ID 끝자리는 정확 매칭에 쓰지 않는다.

설명집은 탐지 범위와 한계를 전달한다. 세 업무의 프롬프트와 탐색 기능은 별도 호스트에서 사용하는 인터페이스다. 콘솔에서 이 저장소를 자동으로 읽으려면 worker 연결과 별도 검증이 필요하다. 이 예시는 콘솔의 코드, 모델, DB, 운영 설정을 변경하지 않는다.

## 새 지식 추가와 검증

[작성 안내](AUTHORING.md)의 형식대로 Markdown을 추가하고 실행한다. `PyYAML`은 편집본을 빌드할 때만 필요하다.

```bash
python3 -m pip install -r requirements-dev.txt
python3 build.py
python3 build.py --check
python3 knowledge.py check
python3 -m unittest discover -s tests -v
```

이 검사는 프론트매터, 연결 관계, 업무별 접근 범위, 생성물 일치와 탐색 결과를 점검한다. 모델의 판정 정확도는 별도 검증이 필요하다.
