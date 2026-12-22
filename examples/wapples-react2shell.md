---
id: WALK-PENTA-RSC
type: 합성 경보 해설
topic: RSC
waf_vendor: Penta Security
synthetic: true
group_id: demo-rsc-vendors
status: draft
version: 0.9.0
updated: '2026-12-22'
---

# 펜타시큐리티 WAPPLES / 탐지 상세와 요청 연결

수집 화면에는 `label=Guide`만 남았다. 동료가 “Guide라는 단어를 막았으면 정상적인 검색 아닌가요?”라고 물었다. **화면에 보이는 값은 전달된 발췌다.** 어떤 입력을 탐지했는지 확인하려면 원래 경보의 탐지 부분과 그 이유를 함께 찾아야 한다.

## 1. 경보에 남은 값

[같은 요청을 네 제품으로 비교하는 실습](vendors.md)의 합성 경보다. 필드명은 비교를 위해 통일했다. 실제 장비가 내보낸 원본 형식과 다를 수 있다.

```json
{
  "capture_id": "demo-rsc-vendors",
  "request_id": "req-c31",
  "service": "help-demo",
  "request_time": "2026-03-10T15:21:00+09:00",
  "method": "POST",
  "path": "/help",
  "vendor": "Penta Security",
  "action": "BLOCK",
  "request_excerpt": "label=Guide",
  "match_location": null,
  "reported_cve": "CVE-2025-55182"
}
```

`match_location`이 비어 있다. `Guide`를 탐지했다는 정보도, 이 값이 정상이라고 확인한 정보도 없다. 요청을 식별할 때는 `req-c31`을 기준으로 서비스와 시각을 함께 맞춘다.

## 2. 지침에서 원자료까지

[첫 프롬프트](../L4/triage.md)에서 `read_event`로 경보를 읽는다. 공개 지식 조회에는 제품과 CVE만 사용한다. [공통 절차](../L4/cybersecurity/react2shell/alert-triage/공통-요청과-서버-영향-근거-확인.md)에서 [펜타시큐리티 WAPPLES 관제 절차](../L4/cybersecurity/react2shell/alert-triage/wapples-탐지-구간과-조치-확인.md)로 들어간다.

[같은 요청과 입력을 구분하는 기준](../L3/cybersecurity/react2shell/wapples-탐지-구간과-서버-입력-비교.md)에서 [문서 이름과 검색어의 쓰임](../L2/cybersecurity/react2shell/wapples-탐지-구간과-서버-입력의-연결.md)을 확인한다.

1. [취약점 해설](../sources/PENTA-RSC.md)은 자산 조사의 출발점이다. [제품 규칙의 공개 범위](../L1/cybersecurity/react2shell/facts/펜타시큐리티-취약점-해설의-적용-범위.md)에서 확인한 대로 해설에는 이번 경보에 대조할 룰 번호가 없다.
2. [탐지 로그 안내](../L1/cybersecurity/react2shell/facts/wapples-탐지-구간과-근거-표시.md)에서 [Control Center 설명](../sources/PENTA-LOG.md)으로 간다. 기간과 URI로 후보를 좁힌다. 같은 요청을 찾은 뒤 데이터 스트림에서 표시된 부분과 해당 탐지의 근거를 함께 읽는다.
3. [룰의 적용과 대응 수위](../L1/cybersecurity/react2shell/facts/wapples-규칙-적용과-대응-수위.md)를 [공식 FAQ](../sources/PENTA-FAQ.md)에서 확인한다. 탐지에 관여한 룰이 실제로 요청을 막았는지 알려면 당시 정책과 같은 요청의 조치 내역이 필요하다.

이 실습에서 `lookup_rule_registry`와 `read_collection_history`는 모두 `not_provided`를 돌려준다. 실제 운영자가 조회해 봤더니 아무것도 없었다는 뜻이 아니다. 다음 비교에서는 조건을 하나씩 바꿔 본다.

## 3. 탐지 상세와 요청 연결

15시 21분에 두 사용자가 같은 도움말 주소를 열었다. 조사 대상은 req-c31이다. 각 행은 서로 다른 가정이다. 기본 경보는 그대로 둔다.

| 추가로 가정한 자료 | 바꿔 쓸 결론 | 판단 근거와 다음 확인 |
| --- | --- | --- |
| 두 요청 모두 POST /help이고 본문 앞부분이 label=Guide다. | 두 건 모두 후보 | 요약에 남은 단어와 경로만으로 같은 요청을 고를 수 없다. 전달 기록에서 두 건을 구분할 값을 찾는다. |
| 검색어를 지목한 탐지 상세가 req-c32에 연결된다. | 이 상세 제외 | 조사 대상은 req-c31이다. 다른 요청의 상세를 빼도 원래 경보의 차단 결과는 남는다. |
| req-c31의 상세에서 문서 이름인 label을 표시했고 탐지 사유도 이 값을 가리킨다. | 문서 이름 탐지 | 검색어가 탐지됐다고 쓸 수 없다. 검색어를 처리한 별도 기록은 독립적으로 검토한다. |
| req-c31의 상세에서 검색어인 argument를 표시했고 탐지 사유도 이 값을 가리킨다. | 검색어 탐지 | 검색어를 조사할 근거가 생겼다. 이 룰이 차단했는지는 당시 대응 설정과 요청별 조치가 있어야 안다. |

## 4. 검색어를 처리한 기록

`read_request_evidence`로 읽은 별도 보관본의 표시용 본문이다. 대괄호 안의 문구는 가린 자리를 표시한다. 사라진 값의 내용이나 길이는 복원할 수 없다.

```text
POST /help
label=Guide&argument=[기록에서 제거]
```

`read_asset_context`의 도움말 명세에서 `label`은 문서 이름이고 `body.argument`는 함수에 넘길 검색어다. 처리 기록이 지목한 쪽은 검색어다. 문서 이름의 탐지 상세만 있다면 이 둘이 같은 부분을 봤다고 할 수 없다. 서버는 RSC를 지원했고 `react-server-dom-webpack` 19.1.1을 사용해 [최초 영향 조건](../L1/cybersecurity/react2shell/vulnerability-advisory/react-서버-컴포넌트-cve-2025-55182-영향-범위.md)에 해당했다.

[처리 기록 원본](incidents/WAF-031.md)에서 가져온 네 조건을 [공통 대조 기준](../L3/cybersecurity/react2shell/의심-입력의-용도와-처리-증거-대조.md)에 따라 읽는다. 원본의 제품 정보는 가져오지 않았다.

| 조건 | `read_correlated_events`의 결과 | 요청에 대한 결론 |
| --- | --- | --- |
| X1 | 같은 검색어를 문자열로 만들던 중 별도 작업 요청이 거부됐다. 정상 대조에서는 문자열만 만들어졌다. | 정상 검색으로 설명하기 어려운 차이가 있어 공격 시도를 뒷받침한다. |
| X2 | 형식 오류만 남았다. | 입력 실수도 가능해 판단을 보류한다. |
| X3 | 요청 식별값이 다르다. | 이 기록을 제외한다. 다른 처리 근거가 없어 보류한다. |
| X0 | 별도 처리 기록을 받지 못했다. | 경보와 공개 자료만 남아 판단을 보류한다. |

## 5. X1 교대 보고와 검토

> 도움말 요청이 차단됐습니다. 발췌에 문서 이름이 남았지만 WAPPLES가 어느 입력을 탐지했는지는 모릅니다. 별도 격리 분석에서 검색어를 읽는 도중 다른 작업이 요구돼 공격 시도를 뒷받침합니다. 운영 서버에서 실행됐는지는 확인되지 않았습니다. 담당자는 req-c31의 탐지 구간과 근거, 당시 정책과 룰별 조치를 함께 확인해 주세요.

[보고서 평가](../L4/cybersecurity/react2shell/analysis-review/wapples-탐지-위치와-차단-사유-검증.md)와 [학습 사례 선정](../L4/cybersecurity/react2shell/case-selection/wapples-탐지-구간과-요청-연결-과제.md)에서는 다음 차이를 살핀다.

탐지 상세의 식별값만 c31에서 c32로 바꿔 보자. 탐지한 입력에 관한 문장은 지워야 한다. 격리 기록이 여전히 c31을 가리키면 시도 판단은 남는다. X3은 거꾸로 격리 기록의 연결이 끊긴 경우다. 어떤 기록이 어긋났는지에 따라 거둘 결론이 다르다.

## 로컬에서 같은 경로 확인

저장소 루트에서 실행한다. 첫 두 명령의 근거 경로와 출처를 대조하고 마지막 명령에서 `WAPPLES` 행을 찾는다. 실제 장비에 요청을 보내지 않는다.

```sh
python3 knowledge.py call trace_basis '{"id":"RSC-10","waf_vendor":"Penta Security","cve":"CVE-2025-55182"}'
python3 knowledge.py prefetch '{"waf_vendor":"Penta Security","cve":"CVE-2025-55182"}'
python3 compare_vendors.py --case X1
```
