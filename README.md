---
id: README
type: 사용 안내
status: draft
version: 0.10.0
updated: '2026-12-22'
---

# Cyber AI Knowledge

**[공격 유형, CVE, WAF 제품별로 지식 찾아보기](INDEX.md)**  /  [한 사건을 세 업무에서 읽는 방법](examples/walkthrough.md)  /  [지식 작성 프롬프트](authoring/prompt.md)  /  [L1부터 L4까지 작성법](AUTHORING.md)

WAF 경보를 분석하고, 답변을 평가하고, 학습 사례 후보를 고르는 에이전트를 위한 공개 지식 저장소다. **지식 한 건은 YAML 프론트매터로 시작하는 Markdown 파일 하나**로 관리한다. JSON은 이 원본에서 만든 검색용 자료다.

**v0.10.0 검토안**  /  2026-12-22 확인  /  공개 출처 66건  /  7개 주제  /  11개 CVE  /  48개 규칙

## React2Shell 제품별 지식과 업무 지침

경보에 표시된 규칙이 무엇을 탐지하는지, 그 규칙이 실제 차단에 관여했는지, 서버가 어떤 입력을 처리했는지는 각각 다른 기록으로 확인한다. 제품별 판단 기준에서 필요한 기록을 찾고, 업무 지침에서 조회 순서와 자료가 부족할 때의 처리 방법을 확인할 수 있다.

[공통 원리](L2/RSC-7.md) / [요청 기록 대조](L3/RSC-COMPARE.md) / [판단 기준](L3/RSC-8.md) / [반례](L3/RSC-9.md)

| 제품별 판단 기준 | 처리 원리 | 업무 지침 | 합성 실습 |
| --- | --- | --- | --- |
| [F5 BIG-IP](L3/RSC-F5-CHECK.md) | [시그니처 일치와 위반별 조치](L2/RSC-F5-FLOW.md) | [경보 분석](L4/triage/RSC-F5-TRIAGE.md) / [평가](L4/evaluate/RSC-F5-EVALUATE.md) / [사례 선정](L4/select/RSC-F5-SELECT.md) | [실습](examples/f5-react2shell.md) |
| [파이오링크 WEBFRONT-K](L3/RSC-PIO-CHECK.md) | [처리 장비와 정책 적용 이력](L2/RSC-PIO-FLOW.md) | [경보 분석](L4/triage/RSC-PIO-TRIAGE.md) / [평가](L4/evaluate/RSC-PIO-EVALUATE.md) / [사례 선정](L4/select/RSC-PIO-SELECT.md) | [실습](examples/piolink-react2shell.md) |
| [펜타시큐리티 WAPPLES](L3/RSC-PENTA-CHECK.md) | [탐지 위치와 서버 입력의 연결](L2/RSC-PENTA-FLOW.md) | [경보 분석](L4/triage/RSC-PENTA-TRIAGE.md) / [평가](L4/evaluate/RSC-PENTA-EVALUATE.md) / [사례 선정](L4/select/RSC-PENTA-SELECT.md) | [실습](examples/wapples-react2shell.md) |
| [모니터랩 AIWAF / AIWAAP](L3/RSC-MON-CHECK.md) | [공개 패턴과 장비 규칙의 대응](L2/RSC-MON-FLOW.md) | [경보 분석](L4/triage/RSC-MON-TRIAGE.md) / [평가](L4/evaluate/RSC-MON-EVALUATE.md) / [사례 선정](L4/select/RSC-MON-SELECT.md) | [실습](examples/monitorapp-react2shell.md) |

## [React2Shell을 네 벤더에서 비교하기](examples/vendors.md)

F5 BIG-IP, 파이오링크 WEBFRONT-K, 펜타시큐리티 WAPPLES, 모니터랩 AIWAF / AIWAAP에서 같은 합성 요청을 분석한다. `python3 compare_vendors.py`로 네 제품의 공개 근거와 처리 흔적에 따라 달라지는 결론을 비교할 수 있다. [지식 색인](INDEX.md)에서 제품별 L4부터 L1까지 원본을 따라간다.

## [React2Shell 경보로 시작하기](examples/incidents.md)

같은 `Publish`가 문서 제목으로 쓰일 때와 게시 작업을 선택할 때 판단 근거가 어떻게 달라지는지 확인한다. [원문과 기능 명세를 비교하는 기준](L3/RSC-COMPARE.md)에서 출처까지 따라갈 수 있다. 3개 합성 사건의 13가지 입력을 제공한다. 사건을 읽는 도구는 공개 지식 검색과 분리되어 있다.

```bash
python3 -m pip install -r requirements-dev.txt
python3 replay.py P1 --discover
python3 replay.py P1
python3 replay.py P2
python3 replay.py P2 --review
```

`--discover`는 경보에서 고른 공개 단서와 지식 진입점을, `--full`은 첫 프롬프트와 사건 증거를 포함한 분석 입력을 보여 준다. `--review`는 별도 검토 답안의 근거를 확인한다. 이 실습은 모델을 호출하지 않는다. 이번에 보강한 판정 검증은 React2Shell 합성 사건에 적용된다.

[오류 5건의 재현 방법과 결과](examples/regression.md)에서 실제로 어느 조건이 판단을 바꾸는지 확인할 수 있다. `python3 verify_mutations.py`는 매번 별도 사본을 만들어 같은 오류가 다시 통과하는지 검사한다.

## 지식이 판단에 도움이 되는지 확인하기

[계층별 작성법](AUTHORING.md)을 읽고 [입력만 보는 실습](authoring/practice.md)을 진행한다. 편집용 의존성을 설치한 뒤 `python3 practice.py S1`과 `python3 practice.py S2`를 차례로 실행하면 같은 주소와 정책이 주어진 두 입력을 비교할 수 있다. 각 요청의 근거를 기록한 뒤 [문항별 검토 기준](authoring/review.md#실습-결과를-대조하는-법)을 연다. 공개 실습 11건은 방법을 검토하는 예시다.

## 무엇부터 찾을까

| 알고 있는 단서 | 시작할 곳 | 확인할 내용 |
| --- | --- | --- |
| 공격 유형 | [SSRF 기준](L3/SSRF-DECIDE.md), [경로 탐색 반례](L3/PATH-EXCEPT.md), [업로드 원리](L2/UPLOAD-MECH.md) | 같은 입력이 어떤 상황에서 정상일 수 있는가 |
| 취약점 번호 | [CVE-2024-53677](L1/cve/CVE-2024-53677.md) | 어떤 제품과 처리 방식이 영향을 받는가 |
| 제품과 규칙 | [AWS WAF 20건](L1/rules/aws), [Cloudflare 7건](L1/rules/cloudflare), [F5 11건](L1/rules/f5), [OWASP CRS 10건](L1/rules/crs) | 어떤 입력을 검사했는가. 공지에 특정 CVE와의 연결이 명시됐는가 |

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
| L4 업무 지침 | 주제별 관제 절차, 평가 기준, 학습 사례 선정 | 33 | [경보 분석](L4/triage), [결과 평가](L4/evaluate), [사례 선정](L4/select) |
| L3 판단 기준 | 판단 기준, 증거 대조와 반례 | 19 | [판단과 예외](L3) |
| L2 취약점 원리 | 입력을 처리하는 과정과 영향 조건 | 11 | [원리](L2) |
| L1 관측 사실 | 제품 규칙, 취약점 공지, 요청 식별, 영향 범위, 수집 조건과 변경 이력 | 93 | [규칙](L1/rules), [CVE](L1/cve), [기타 사실](L1/facts) |

L1과 L2는 공개 자료를 바탕으로 작성한다. React2Shell 실습용 요청과 환경 설정, 분석 결과는 [합성 사례](examples/vendors.md)에 따로 둔다. L3과 L4는 검토용 제안이다. 위 156건 외에 [출처](sources) 66건, L4 시작 프롬프트 3종, [읽기 전용 도구](L4/tools.json) 7종, [합성 사례](examples/pairs) 7쌍이 있다. 실제 고객 요청이나 분석가의 과거 판정은 포함하지 않는다.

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

호스트는 `system`을 먼저 적용하고 `routes`와 `sources`를 참조 자료로 구분해 전달한다. 평가와 사례 선정에서는 제품 범위에 맞는 합성 쌍이 있으면 `example`도 제공한다. 검색 인수에는 공개 용어만 사용한다. 운영 요청과 쿠키는 이 저장소와 조회 인수에 넣지 않는다.

규칙이 검색됐지만 입력한 CVE와 직접 연결되지 않으면 `unverified_mapping`을 반환한다. 조회 조건을 동시에 만족하는 경로가 없으면 `no_match`, 여러 주제가 남으면 `ambiguous`와 후보 목록을 반환한다. `no_match`만으로 해당 CVE나 제품의 개별 지식이 없다고 단정하지 않는다.

시그니처가 등록된 규칙과 불일치하더라도 `React2Shell`처럼 공개 주제명 하나와 정확히 같으면 해당 제품의 주제를 탐색한다. 앞뒤 공백과 주제명 대소문자는 무시한다. 이 경우에도 규칙 대응은 `unmatched`다. 임의의 로그 문구나 부분 문자열에서는 주제를 추정하지 않는다.

예를 들어 Cloudflare 규칙의 끝자리와 CVE를 함께 전달하면 전체 ID가 없어 규칙을 확정할 수 없다. 이때도 제품 범위는 유지된다.

```bash
python3 knowledge.py prefetch '{"waf_vendor":"Cloudflare","signature":"5fb92fba","cve":"CVE-2025-55182"}'
```

위 결과의 `rule_lookup.status`는 `unmatched`, `retrieval`은 `context_found`다. Cloudflare의 참고 자료와 공통 지식 경로를 찾았다는 뜻이다. 입력한 규칙이 확인됐거나 요청 판정이 끝났다는 의미는 없다.

## 새 지식 추가와 검증

AI와 함께 작성할 때는 [작성 프롬프트 사용법](AUTHORING.md#ai와-함께-지식-쓰기)에서 시작한다. [웹프론트-K 퇴고 예시](authoring/reader-example.md)에서 제품의 공개 사실, 차단 원인을 판단하는 기준, 사건별 증거와 결과를 어떻게 나누는지 볼 수 있다.

[작성 안내](AUTHORING.md)의 형식대로 Markdown을 추가하고 실행한다. `PyYAML`은 Markdown 빌드와 작성자용 실습에 사용한다.

```bash
python3 -m pip install -r requirements-dev.txt
python3 build.py
python3 build.py --check
python3 knowledge.py check
python3 -m unittest discover -s tests -v
```

이 검사는 프론트매터, 연결 관계, 업무별 접근 범위, 생성물 일치와 탐색 결과를 점검한다. 모델의 판정 정확도는 별도 검증이 필요하다.
