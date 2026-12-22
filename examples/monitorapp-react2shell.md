---
id: WALK-MON-RSC
type: 합성 경보 해설
topic: RSC
waf_vendor: MONITORAPP
synthetic: true
group_id: demo-rsc-vendors
status: draft
version: 0.9.0
updated: '2026-12-22'
---

# 모니터랩 AIWAF / AIWAAP / 보고서 번호의 의미

인계 메모에 “736 확인”이라고 적혀 있다. **분석자가 참고한 보고서에 736이 있는지, 장비가 요청을 검사할 때 736을 기록했는지**에 따라 인계서에 쓸 문장이 달라진다. 이 사례에서 736이 나온 곳은 보고서다.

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
  "vendor": "MONITORAPP",
  "action": "BLOCK",
  "request_excerpt": "label=Guide",
  "match_location": null,
  "reported_cve": "CVE-2025-55182"
}
```

경보에는 736이 없다. [비교 설정](vendors.md)의 `profiles.MON.report_pattern`에 분석자가 넣어 둔 참조값이다. 현장 룰 번호를 담는 `rule_ref`로 이 값을 복사하면 자료의 작성자가 달라진다.

## 2. 지침에서 원자료까지

[첫 프롬프트](../L4/triage.md)에서 `read_event`로 경보를 읽는다. 공개 지식 조회에는 제품과 CVE만 사용한다. [공통 절차](../L4/cybersecurity/react2shell/alert-triage/공통-요청과-서버-영향-근거-확인.md)에서 [모니터랩 AIWAF / AIWAAP 관제 절차](../L4/cybersecurity/react2shell/alert-triage/모니터랩-패턴-출처와-적용-판본-확인.md)로 들어간다.

[패턴 대조 기준](../L3/cybersecurity/react2shell/모니터랩-패턴-출처와-차단-사유-판정.md)에서 [공개 목록과 실제 탐지의 차이](../L2/cybersecurity/react2shell/모니터랩-패턴-적용과-요청별-조치.md)를 확인한다.

1. [736 항목](../L1/cybersecurity/react2shell/facts/모니터랩-736-서버-컴포넌트-원격-실행-패턴.md)에서 [모니터랩 영문 보고서 4절](../sources/MON-EN.md)로 들어간다. [737](../L1/cybersecurity/react2shell/facts/모니터랩-737-원격-실행-패턴-식별-범위.md)과 [738](../L1/cybersecurity/react2shell/facts/모니터랩-738-유니코드-표기의-의미.md)은 별도 행이다. [2248](../L1/cybersecurity/react2shell/facts/모니터랩-2248-범용-템플릿-주입-패턴.md)은 기존 범용 항목이다.
2. [제품 범위](../L1/cybersecurity/react2shell/facts/모니터랩-공개-패턴과-제품별-적용-범위.md)에서 이름과 판본을 구분한다. AIWAF와 AIWAAP의 이름이 이어져도 모든 설치 환경에서 번호의 의미가 같은지는 별도로 확인한다.
3. [판본별 안내](../L1/cybersecurity/react2shell/facts/모니터랩-판본별-조치와-cve-조회.md)를 따른다. [AIWAF-VE v5 안내서](../sources/MON-VE5.md)에는 조치를 표시한 열이 나온다. [AIWAAP-VE v6 AWS 사양](../sources/MON-VE6.md)에는 개별 패턴의 CVE 조회 기능이 나온다. 어느 자료도 이번 장비의 조회 결과를 담고 있지 않다.

이 실습에서 `lookup_rule_registry`와 `read_collection_history`는 모두 `not_provided`를 돌려준다. 실제 운영자가 조회해 봤더니 아무것도 없었다는 뜻이 아니다. 다음 비교에서는 조건을 하나씩 바꿔 본다.

## 3. 보고서 번호의 의미

분석자가 참고하는 보고서 행만 바꾼다. 현장 패턴 대장과 당시 정책은 제공하지 않는다. 각 행은 서로 다른 가정이다. 기본 경보는 그대로 둔다.

| 추가로 가정한 자료 | 바꿔 쓸 결론 | 판단 근거와 다음 확인 |
| --- | --- | --- |
| 736은 RSC 원격 코드 실행 항목이다. | 전용 항목 확인 | 공개 보고서에서 RSC 대응 근거를 찾았다. 현장 패턴의 이름과 CVE 연결을 대조한다. |
| 737은 RSC 원격 코드 실행 (2) 항목이다. | 별도 전용 항목 | 736과 다른 행이다. 번호가 연속이라는 이유로 같은 규칙이거나 이전 패턴을 대체했다고 쓰지 않는다. |
| 738은 유니코드 표기가 붙은 RSC 원격 코드 실행 (3) 항목이다. | 문자 표현 미확인 | 전용 항목이다. 실제 요청의 표현이 어떻게 바뀌었는지는 보관본과 수집 이력에서 확인한다. |
| 2248은 기존 JavaScript 서버 측 템플릿 주입 항목이다. | 범용 항목으로 변경 | 다른 템플릿 입력에도 관련될 수 있다. 이 번호 하나로 React2Shell을 특정할 수 없다. |

## 4. 검색어를 처리한 기록

`read_request_evidence`로 읽은 별도 보관본의 표시용 본문이다. 대괄호 안의 문구는 가린 자리를 표시한다. 사라진 값의 내용이나 길이는 복원할 수 없다.

```text
POST /help
label=Guide&argument=[기록에서 제거]
```

참조 번호를 바꿔도 `read_asset_context`의 명세는 그대로다. RSC를 지원하는 서버가 `react-server-dom-webpack` 19.1.1을 사용해 [최초 영향 조건](../L1/cybersecurity/react2shell/vulnerability-advisory/react-서버-컴포넌트-cve-2025-55182-영향-범위.md)에 해당했다. 도움말 함수에는 검색어 문자열만 넘겨야 한다. 그 값이 만들어지는 중 별도 작업이 요구됐는지 살핀다. 보고서 번호로 이 단계를 대신 설명할 수 없다.

[처리 기록 원본](incidents/WAF-031.md)에서 가져온 네 조건을 [공통 대조 기준](../L3/cybersecurity/react2shell/의심-입력의-용도와-처리-증거-대조.md)에 따라 읽는다. 원본의 제품 정보는 가져오지 않았다.

| 조건 | `read_correlated_events`의 결과 | 요청에 대한 결론 |
| --- | --- | --- |
| X1 | 같은 검색어를 문자열로 만들던 중 별도 작업 요청이 거부됐다. 정상 대조에서는 문자열만 만들어졌다. | 정상 검색으로 설명하기 어려운 차이가 있어 공격 시도를 뒷받침한다. |
| X2 | 형식 오류만 남았다. | 입력 실수도 가능해 판단을 보류한다. |
| X3 | 요청 식별값이 다르다. | 이 기록을 제외한다. 다른 처리 근거가 없어 보류한다. |
| X0 | 별도 처리 기록을 받지 못했다. | 경보와 공개 자료만 남아 판단을 보류한다. |

## 5. X1 교대 보고와 검토

> 15시 21분 요청이 차단됐습니다. 736은 보고서에서 확인한 RSC 전용 항목입니다. 장비의 실제 일치 패턴과 차단 원인은 미확인입니다. 격리 환경에서 검색어를 만드는 중 별도 작업이 요구돼 공격 시도로 판단합니다. 운영 서버의 수신과 실행은 확인하지 못했습니다. 담당자는 당시 제품 판본과 패턴 대장, 해당 요청의 패턴별 결과를 대조해 주세요.

[보고서 평가](../L4/cybersecurity/react2shell/analysis-review/모니터랩-패턴-출처와-조치-검증.md)와 [학습 사례 선정](../L4/cybersecurity/react2shell/case-selection/모니터랩-패턴-분류와-현장-적용-과제.md)에서는 다음 차이를 살핀다.

736을 2248로만 바꾸면 “RSC 전용 항목”을 “기존 범용 항목”으로 고친다. X1의 공격 시도 판단은 유지한다. 736은 그대로 두고 X3으로 바꾸면 전용 항목이라는 설명이 남고 공격 시도 판단을 보류한다. 이 두 변경을 서로 다른 문제로 낸다.

## 로컬에서 같은 경로 확인

저장소 루트에서 실행한다. 첫 두 명령의 근거 경로와 출처를 대조하고 마지막 명령에서 `AIWAF / AIWAAP` 행을 찾는다. 실제 장비에 요청을 보내지 않는다.

```sh
python3 knowledge.py call trace_basis '{"id":"RSC-10","waf_vendor":"MONITORAPP","cve":"CVE-2025-55182"}'
python3 knowledge.py prefetch '{"waf_vendor":"MONITORAPP","cve":"CVE-2025-55182"}'
python3 compare_vendors.py --case X1
```
