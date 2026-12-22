---
id: GUIDE-RSC-INCIDENTS
type: 관제 실습
topic: RSC
status: draft
version: 0.6.0
updated: '2026-12-22'
---

# React2Shell 경보에서 판단의 근거를 추적하기

첫 화면에 `displayName=Kim`만 보인다. 대장을 열자 React2Shell 관련 규칙이다. 여기서 무엇을 더 알아야 요청의 정오탐을 구분할 수 있을까? 이 실습은 **무엇을 탐지하는 규칙인지, 실제로 어떤 입력이 들어왔는지, 대상 서버에서 무슨 일이 있었는지**를 서로 다른 자료에서 확인한다.

## 먼저 두 경보를 비교한다

저장소 루트에서 Python 3.10 이상과 [편집용 의존성](../requirements-dev.txt)을 사용한다. 조회와 대조 과정은 오프라인에서 실행된다.

```bash
python3 -m pip install -r requirements-dev.txt
python3 replay.py P1 --discover
python3 replay.py P1
python3 replay.py P2
```

두 출력에서 `read_request_evidence.data.text`와 `read_asset_context.data.route_contract`를 대조한다. 어디까지 같은가? 두 경우 모두 `Publish`가 요청 본문의 어느 필드에 있는가? 그 필드는 사용자가 읽은 글을 기록하는가, 제출할 작업을 선택하는가? 권한 정책은 그중 어떤 동작에 적용되는가?

```bash
python3 replay.py P2 --full
python3 replay.py P2 --review
```

`--full`은 지식과 사건 자료를 분리한 전체 입력이다. `--review`는 작성자가 별도로 기록한 검토 예시다. 둘은 함께 실행할 수 없다. 실습 코드는 두 조회 방식과 인용 연결을 비교하며 모델을 호출하거나 판정을 생성하지 않는다.

## 첫 검색 단서는 어디에서 오는가

각 사건의 `event`에서 직접 탐색을 시작한다. 첫 지침이 허용한 공개 식별자만 대조한다. 입력 파일에 사전 검색용 `lookup`이나 진입점 ID를 지정할 필요가 없다. `--discover`에서 다음 차이를 확인할 수 있다.

| 경보 | 관측한 단서 | 검색에서 확인한 범위 |
| --- | --- | --- |
| H | `reported_cve` | 경보에 표시된 CVE의 주제를 찾는다. H5에서 대장 확인이 실패해도 이 검색 단서는 남는다. |
| P | `alert_name` | 공개 주제명과 같아서 해당 제품의 지식을 찾는다. 개별 규칙은 미확인이다. |
| X | `rule_ref`, `ruleset` | 제품과 공개 규칙 및 그룹이 모두 일치한다. 요청의 실제 일치 위치는 별도로 본다. |

**단서를 가리는 실습**에서는 P1의 사본에서 탐지명만 제거한다. 발췌 안에 주제명이 있더라도 이를 검색어로 쓰지 않는다. Cloudflare라는 정보만으로는 여러 주제가 남는다. `replay`는 이때 `no_public_clue`로 멈춘다. 모델의 자율 탐색 성능은 이 비교에서 측정하지 않는다.

```python
from knowledge import Knowledge
from replay import cases, discover

kb = Knowledge("triage")
incident, _ = cases(kb)["P1"]
event = incident.call("read_event", {})["data"]
del event["alert_name"]
event["request_excerpt"] = "React2Shell"
keys = discover(kb, event)
assert keys == {"waf_vendor": "Cloudflare"}
assert kb.prefetch(**keys)["retrieval"] == "ambiguous"
```

## 한 경보에서 결론에 도달하는 과정

```mermaid
flowchart TD
  A["L4 첫 지침과 합성 경보"] --> B["공개 식별자만 선택"]
  A --> C["호스트가 한 사건의 자료만 제공"]
  B --> D["제품 범위에서 RSC-10 확인"]
  D --> E["RSC-8 판단 기준과 RSC-9 반례"]
  E --> F["RSC-COMPARE와 RSC-7 처리 단계"]
  F --> G["제품과 React 문서의 설명 범위 확인"]
  C --> H{"수집 키와 인용 범위가 맞는가"}
  H -->|일치| I["값의 위치와 처리 명세 대조"]
  H -->|충돌| J["해당 자료만 제외"]
  H -->|미확인| K["필요한 연결 자료 지정"]
  G --> I
  J --> L["남은 근거로 요청 판단"]
  I --> L
  K --> L
  L --> M["규칙 대응과 서버 영향 별도 기록"]
```

1. 호스트가 [triage](../L4/triage.md) 본문을 첫 지침으로 정한다. 분석가는 경보의 요청 발췌와 장비 조치를 분리한다. 일치 위치가 비어 있다면 발췌에 보이는 값을 탐지 원인으로 대신 쓰지 않는다.
2. [공개 지식 도구](../knowledge.py)가 제품과 공개 단서로 [RSC-10](../L4/cybersecurity/react2shell/alert-triage/공통-요청과-서버-영향-근거-확인.md)을 찾는다. H에서 사용한 CVE는 검색 단서다. P에서는 `React2Shell`이 주제명과 정확히 같아 제품 범위를 유지하고 `unmatched`로 검색을 이어 간다. X에서는 규칙 그룹과 이름이 일치한다. 어느 경우에도 조회 결과는 사건의 정답이 될 수 없다.
3. `trace_basis`에서 [RSC-8](../L3/cybersecurity/react2shell/공격-시도와-서버-영향-구분.md), [RSC-9](../L3/cybersecurity/react2shell/요청-판정을-바꾸는-반례.md), [RSC-COMPARE](../L3/cybersecurity/react2shell/의심-입력의-용도와-처리-증거-대조.md), [RSC-7](../L2/cybersecurity/react2shell/서버-함수의-요청-처리와-관측-한계.md)을 따라간다. 각 지식의 `basis`는 직접 근거가 되는 다른 문서를, `source_ids`는 외부 출처 카드를 가리킨다. `read_source`는 카드의 URL과 요약, 정정 관계를 반환한다.
4. 예를 들어 P의 처리 방식은 `read_asset_context.data.route_contract`에서 확인한다. [React 공식 문서](../sources/REACT-SERVER.md)는 정상 호출에서도 인수가 전송되는 이유를 설명한다. 이 서비스가 인수를 어떤 업무에 쓰는지는 합성 기능 명세에서만 확인할 수 있다.
5. 주장마다 관측된 값과 위치, 관련 처리 단계, 근거 지식과 출처, 반대 설명을 적는다. 누락된 자료가 결론을 바꿀 수 있다면 어떤 담당자가 어떤 자료를 확인해야 하는지 남긴다.

## 사건 증거를 읽는 도구

[Incident](../evidence.py)는 호스트가 사전에 선택한 한 사건을 메모리에서 읽는다. 여섯 도구에 전달할 인수는 모두 `{}`이다. 다른 사건의 ID, 저장 경로, 외부 주소나 검색어를 받을 수 없다.

| 도구 | 자료와 사용할 범위 | 대조할 조건 |
| --- | --- | --- |
| `read_event` | 경보, 요청 발췌, 관측된 조치 | 경보가 보여 주지 않는 값은 추정하지 않는다. |
| `read_request_evidence` | 별도 요청 보관본과 인용 위치 | `span`은 문자 기준의 시작 포함, 끝 제외 범위다. 값과 범위가 다르면 이 자료를 제외한다. |
| `lookup_rule_registry` | 사건 당시 정책과 규칙 대장 | 제품, 규칙 집합, 대장 참조, 정책 버전 및 전체 ID 확인 상태가 필요하다. |
| `read_collection_history` | 해당 저장소가 일치값을 받은 시점 | 제품 자체의 기록 조건을 관제 저장소의 적재 이력과 구별한다. |
| `read_asset_context` | 배포본, 인수 처리 방식과 권한 | 명세에 따른 가능성과 실제 처리를 구분한다. |
| `read_correlated_events` | 해당 요청과 연결된 처리 기록 | 격리 분석과 운영 대상의 관측을 분리한다. |

`binding`은 호스트가 자료에 연결한 사건 참조다. 수집 키, 요청 키, 서비스, 시각, 메서드, 경로를 정확히 비교한다. 경보 시각은 시간대가 포함된 동일한 표기로 정규화해 제공한다. 이는 제공받은 참조의 일관성 검사다. 수집기관의 진위나 원본의 완전성을 보증하지 않는다.

`available`이면 제공된 필드만 사용한다. `not_provided`는 자료 미제공, `unverified`는 확인 조건 부족, `conflict`는 자료 충돌이다. 거절된 값은 도구 응답에 포함하지 않는다. 저장소에 일치 기록이 반드시 존재한다거나 아예 없다는 의미로 해석하지 않는다.

예를 들어 P4의 응답은 `{"status":"conflict","issue":"binding","conflicting_fields":["capture_id"]}`다. 어느 항목이 달랐는지 알려 주되 잘못 연결된 보관본의 값은 반환하지 않는다. X3의 `request_id` 충돌과 구분한다. P5는 `span`과 `quote`가 맞지 않는다.

P의 `plain_form`은 인코딩하지 않은 단순 `key=value` 쌍을 `&`로 연결한 합성 형식이다. 문자 범위가 해당 값에 속하는지 대조하고, 제목과 작업 권한을 비교할 때는 값 전체를 확인한다. 중복 키, 인코딩, 지원하지 않는 형식은 확인을 유보한다. 일반 HTTP 요청을 복원하는 파서로 사용하지 않는다. X의 `redacted`는 원문 내용이 제거된 표시용 문자열이다. 해당 문자열의 내용으로 동작을 추정하지 않는다.

`read_collection_history.next_lookup`은 일치값을 추가로 찾아야 할 때 쓴다. `confirm_scope`는 시각과 필드 확인, `confirm_backfill`은 소급 적재 범위 확인, `check_record`는 해당 저장소의 개별 기록 확인, `alternate_archive`는 별도 승인 보관본 확인이다.

## 직접 탐색과 사전 조회

```python
from knowledge import Knowledge
from replay import cases, direct, replay

kb = Knowledge("triage")
incident, lookup = cases(kb)["P2"]
start = kb.start()
tools = start["tools"] + incident.tools()
event = incident.call("read_event", {})
request = incident.call("read_request_evidence", {})
contract = incident.call("read_asset_context", {})
manual = direct(kb, lookup)
packet = replay(kb, incident)
assert packet["knowledge"]["routes"] == manual["routes"]
assert packet["evidence"]["read_request_evidence"] == request
```

직접 탐색에서는 `start["system"]`을 먼저 제공한다. 공개 지식 도구는 `kb.call`, 사건 도구는 `incident.call`로 분리한다. 사전 조회에서는 `packet["knowledge"]`와 `packet["evidence"]`를 구분해 전달하며 추가 호출 도구는 제공하지 않는다. 사건 도구는 이 실습에서만 별도 제공한다. 공개 지식만 불러오는 기본 `Knowledge`는 사건에 접근할 수 없다.

## 실습 목록

| 입력 | 원본 | 하나씩 바꾸는 조건 |
| --- | --- | --- |
| H1~H5 | [WAF-017](incidents/WAF-017.md) | 수집 시작 시점, 소급 적재 여부, 전체 ID 확인 상태 |
| P1~P5 | [WAF-024](incidents/WAF-024.md) | 처리 명세, 수집 키, 인용 위치 |
| X1~X3 | [WAF-031](incidents/WAF-031.md) | 독립된 처리 기록의 관측 내용 또는 요청 참조 |

모든 사례는 합성이다. [검토 기준](incident-review.md)의 답과 비교할 때는 결론뿐 아니라 어떤 사건 필드와 원문을 사용했는지 확인한다. `--review`는 사건 필드, 연결 경로, 충돌 항목, 판정 근거 유형과 수집 조치를 대조한다. [검증 범위와 재현 방법](regression.md)을 참조한다. 문장의 의미나 모델의 정확성을 자동 채점하지 않는다.
