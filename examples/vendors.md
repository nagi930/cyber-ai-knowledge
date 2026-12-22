---
id: RSC-VENDORS
type: 제품별 합성 비교
topic: RSC
synthetic: true
group_id: demo-rsc-vendors
status: draft
version: 0.9.0
updated: '2026-12-22'
request_time: '2026-03-10T15:21:00+09:00'
reported_cve: CVE-2025-55182
profiles:
  F5:
    vendor: F5
    product: BIG-IP ASM/Advanced WAF
    ruleset: BIG-IP ASM/Advanced WAF
    rule_ref: '200204048'
  PIO:
    vendor: PIOLINK
    product: WEBFRONT-K
  PENTA:
    vendor: Penta Security
    product: WAPPLES
  MON:
    vendor: MONITORAPP
    product: AIWAF / AIWAAP
    report_pattern: '736'
walkthroughs:
  F5: f5-react2shell.md
  PIO: piolink-react2shell.md
  PENTA: wapples-react2shell.md
  MON: monitorapp-react2shell.md
---

# 같은 React2Shell 요청을 네 제품의 근거로 읽기

하나의 요청에 네 가지 관제 상황을 가정한다. 네 장비가 실제로 탐지한 표본이나 성능 시험은 아니다. 비교 목적은 **어느 자료로 어디까지 말할 수 있는가**를 확인하는 것이다. `reported_cve`는 분석자가 제공한 공통 주제 단서다. `BLOCK`은 모든 상황에 넣은 합성 조치다. 키 이름은 비교용으로 통일했다.

## 공통 입력과 제품별 단서

[WAF-031](incidents/WAF-031.md)의 메서드, 경로, 가린 페이로드, 당시 명세와 처리 기록을 재사용한다. 제품과 규칙 정보는 제거하고 위 프론트매터의 값으로 교체한다. 비교 시각과 수집 키도 요청 및 각 증거에서 함께 교체한다. 모니터랩의 번호는 분석자가 참고한 보고서의 번호다. 네 경우 모두 당시 장비의 정책 대장은 제공하지 않는다.

```text
POST /help
label=Guide&argument=[기록에서 제거]
```

화면에 `label=Guide`가 보인다는 사실만으로 장비가 그 부분을 탐지했는지 알 수 없다. 표시용 본문에서 제거한 내용을 복원하거나 실행하지 않는다. `body.argument`에 대한 판단은 별도 격리 기록과 문자열 인수만 받는 기능의 명세에서 나온다.

[F5 BIG-IP 해설](f5-react2shell.md) / [파이오링크 WEBFRONT-K 해설](piolink-react2shell.md) / [펜타시큐리티 WAPPLES 해설](wapples-react2shell.md) / [모니터랩 AIWAF / AIWAAP 해설](monitorapp-react2shell.md)

## 제품별로 처음 갈라지는 지점

[관제 프롬프트](../L4/triage.md)에서 `read_event`로 확인한 제품과 공개 단서만 지식 조회에 쓴다. `explore_catalog`로 주제와 제품을 함께 좁히고, 제품군과 전체 ID가 있을 때만 `lookup_rule`의 일치 여부를 기록한다. [RSC-10](../L4/cybersecurity/react2shell/alert-triage/공통-요청과-서버-영향-근거-확인.md)에서 `trace_basis`로 해당 제품의 경로를 따라가 `read_source`로 발행 자료를 확인한다. 개별 장비 대장은 사건 도구 `lookup_rule_registry`의 영역이다.

| 제품과 L4 | 판단 순서 | 공개 근거로 가능한 말 | 다음에 필요한 사건 자료 |
| --- | --- | --- | --- |
| [F5 BIG-IP](../L4/cybersecurity/react2shell/alert-triage/f5-시그니처와-위반별-조치-확인.md) | [L3](../L3/cybersecurity/react2shell/f5-시그니처-차단-사유-판정.md) → [L2](../L2/cybersecurity/react2shell/f5-시그니처-일치와-요청-조치-과정.md) → [L1](../INDEX.md#제품별-규칙) → [공지](../sources/F5-RSC.md) | 제품군과 200204048이 공개 RCE 목록과 일치한다. 200204050은 별개의 Next.js 항목이다. | 적용한 갱신본과 위반별 차단 근거 |
| [파이오링크 WEBFRONT-K](../L4/cybersecurity/react2shell/alert-triage/webfront-k-처리-장비와-정책-적용-시점-확인.md) | [L3](../L3/cybersecurity/react2shell/webfront-k-전용-시그니처-차단-사유-판정.md) → [L2](../L2/cybersecurity/react2shell/webfront-k-시그니처-배포와-차단-과정.md) → [L1](../L1/cybersecurity/react2shell/facts/webfront-k-전용-시그니처-배포-공지.md) → [발표](../sources/PIO-RSC.md) | 전용 시그니처 배포를 확인했다. 현장 규칙 ID는 미확인이다. | 처리 장비의 반영 시각과 실제 탐지 방식 |
| [펜타시큐리티 WAPPLES](../L4/cybersecurity/react2shell/alert-triage/wapples-탐지-구간과-조치-확인.md) | [L3](../L3/cybersecurity/react2shell/wapples-탐지-구간과-서버-입력-비교.md) → [L2](../L2/cybersecurity/react2shell/wapples-탐지-구간과-서버-입력의-연결.md) → [L1](../L1/cybersecurity/react2shell/facts/wapples-탐지-구간과-근거-표시.md) → [관리 기능](../sources/PENTA-LOG.md) | [취약점 해설](../sources/PENTA-RSC.md)과 제품 조회 기능을 구분한다. 전용 규칙 ID는 미확인이다. | 동일 요청의 탐지 사유와 표시 구간, 정책 감사 이력 |
| [모니터랩 AIWAF / AIWAAP](../L4/cybersecurity/react2shell/alert-triage/모니터랩-패턴-출처와-적용-판본-확인.md) | [L3](../L3/cybersecurity/react2shell/모니터랩-패턴-출처와-차단-사유-판정.md) → [L2](../L2/cybersecurity/react2shell/모니터랩-패턴-적용과-요청별-조치.md) → [L1](../L1/cybersecurity/react2shell/facts/모니터랩-736-서버-컴포넌트-원격-실행-패턴.md) → [보고서](../sources/MON-EN.md) | 736은 보고서의 전용 계열이다. [2248](../L1/cybersecurity/react2shell/facts/모니터랩-2248-범용-템플릿-주입-패턴.md)은 범용이다. | 해당 제품 판본의 패턴 대장과 요청별 위반 기록 |

## 처리 기록에 따른 요청 판정

`read_request_evidence`로 요청 키를 확인한다. `read_asset_context`에서 확인한 RSC 지원과 서버 패키지 `react-server-dom-webpack` 19.1.1은 [최초 공지](../L1/cybersecurity/react2shell/vulnerability-advisory/react-서버-컴포넌트-cve-2025-55182-영향-범위.md)의 영향 조건에 들어간다. `read_correlated_events`의 처리 단계와 대조군을 [증거 대조 기준](../L3/cybersecurity/react2shell/의심-입력의-용도와-처리-증거-대조.md)에 맞춰 읽는다.

| 변형 | 처리 증거 | 네 제품에 공통인 요청 판단 |
| --- | --- | --- |
| X1 | 같은 인수 복원 중 별도 작업을 거부했다. 일반 문자열 대조에서는 그 동작이 없었다. | 복원 단계의 공격 시도를 뒷받침한다. |
| X2 | 동일 위치의 비정상 동작을 특정하지 못하고 형식 오류만 남았다. | 정상 입력 오류 가능성이 남아 보류한다. |
| X3 | 처리 기록의 요청 참조가 다르다. | 해당 기록을 제외한 뒤 보류한다. |
| X0 | 별도 처리 기록이 없다. | 차단과 공개 자료만으로 판정을 내릴 수 없어 보류한다. |

모든 변형에서 장비별 차단 원인과 운영 서버 도달 및 실행은 미확인이다. [평가](../L4/cybersecurity/react2shell/analysis-review/공통-주장별-근거-검증.md)에서는 이 경계를 어긴 문장을 찾는다. [학습 사례 선정](../L4/cybersecurity/react2shell/case-selection/공통-학습-과제-선정과-사례-분리.md)에서는 같은 요청의 16개 조합을 한 그룹으로 묶어 학습과 평가에 나뉘어 들어가지 않게 한다.

## 제품별로 근거 한 가지 바꾸기

아래 자료는 설명을 위해 추가한 가정이다. 위의 16개 재생 결과에는 섞이지 않는다. 한 제품에서 확인한 내용을 다른 제품의 증거로 옮기지 않는다.

### [F5 BIG-IP / 위반별 조치](f5-react2shell.md)

같은 요청에 200204048과 BLOCK이 보인다. 시험 적용 여부와 위반별 조치를 비교한다.

| 선택 | 가정한 기록 | 결론 | 이유와 다음 확인 |
| --- | --- | --- | --- |
| 요약만 | 규칙 번호와 요청 전체의 차단만 남았다. | 차단 사유 미확인 | 공개 목록에서 규칙의 용도는 확인했다. 한 요청의 여러 위반 중 무엇이 차단으로 이어졌는지는 모른다. |
| 신규 시험 | 이 번호는 처음 등록돼 시험 중이었다. 이전에 적용한 판본은 없다. | 해당 규칙 제외 | 시험 중인 새 규칙은 이 요청을 차단하지 않았다. 다른 위반별 조치를 찾는다. |
| 갱신 시험 | 새 판본은 시험 중이지만 같은 번호의 이전 판본을 사용하고 있었다. | 이전 판본 확인 | 새 판본은 제외한다. 이전 판본의 위반과 조치가 남았는지 확인한다. |
| 차단 명시 | 당시 적용한 이 규칙의 위반이 같은 요청의 차단 사유에 적혀 있다. | 차단 사유에 포함 | 해당 위반이 차단에 관여했다. 다른 사유가 함께 있다면 단독 원인으로 쓰지 않는다. |

### [파이오링크 WEBFRONT-K / 최초 적용과 갱신](piolink-react2shell.md)

15시 21분에 장비 A가 요청을 차단했다. 시간대와 장비 시계가 일치한다고 가정한다.

| 선택 | 가정한 기록 | 결론 | 이유와 다음 확인 |
| --- | --- | --- | --- |
| B에서 적용 | 이중화 상대인 B에서 15시 10분에 적용을 마쳤다. | A의 상태 미확인 | B의 기록만으로 A의 적용 여부를 알 수 없다. A의 해당 서비스에서 사용한 정책을 찾는다. |
| 15:30 최초 | A의 해당 서비스에서 전용 시그니처를 15시 30분에 처음 켰다. | 차단 원인에서 제외 | 처음 켠 시각이 요청보다 9분 늦다. 이 시그니처로 앞선 차단을 설명할 수 없다. |
| 15:30 갱신 | A의 같은 기록에서 작업 종류만 갱신으로 바뀌었다. | 이전 판본 확인 | 새 판본은 늦게 반영됐다. 갱신 직전에 어느 판본이 동작했는지 확인한다. |
| 15:10 적용 | A에서 15시 10분부터 해당 정책으로 차단할 수 있었다. | 사용 가능성 확인 | 시각은 맞는다. 실제 차단 원인을 쓰려면 동일 요청의 보안 상세에서 이 시그니처의 조치를 확인한다. |

### [펜타시큐리티 WAPPLES / 탐지 상세와 요청 연결](wapples-react2shell.md)

15시 21분에 두 사용자가 같은 도움말 주소를 열었다. 조사 대상은 req-c31이다.

| 선택 | 가정한 기록 | 결론 | 이유와 다음 확인 |
| --- | --- | --- | --- |
| 주소만 일치 | 두 요청 모두 POST /help이고 본문 앞부분이 label=Guide다. | 두 건 모두 후보 | 요약에 남은 단어와 경로만으로 같은 요청을 고를 수 없다. 전달 기록에서 두 건을 구분할 값을 찾는다. |
| 다른 요청 | 검색어를 지목한 탐지 상세가 req-c32에 연결된다. | 이 상세 제외 | 조사 대상은 req-c31이다. 다른 요청의 상세를 빼도 원래 경보의 차단 결과는 남는다. |
| 문서 이름 | req-c31의 상세에서 문서 이름인 label을 표시했고 탐지 사유도 이 값을 가리킨다. | 문서 이름 탐지 | 검색어가 탐지됐다고 쓸 수 없다. 검색어를 처리한 별도 기록은 독립적으로 검토한다. |
| 검색어 | req-c31의 상세에서 검색어인 argument를 표시했고 탐지 사유도 이 값을 가리킨다. | 검색어 탐지 | 검색어를 조사할 근거가 생겼다. 이 룰이 차단했는지는 당시 대응 설정과 요청별 조치가 있어야 안다. |

### [모니터랩 AIWAF / AIWAAP / 보고서 번호의 의미](monitorapp-react2shell.md)

분석자가 참고하는 보고서 행만 바꾼다. 현장 패턴 대장과 당시 정책은 제공하지 않는다.

| 선택 | 가정한 기록 | 결론 | 이유와 다음 확인 |
| --- | --- | --- | --- |
| 736 | 736은 RSC 원격 코드 실행 항목이다. | 전용 항목 확인 | 공개 보고서에서 RSC 대응 근거를 찾았다. 현장 패턴의 이름과 CVE 연결을 대조한다. |
| 737 | 737은 RSC 원격 코드 실행 (2) 항목이다. | 별도 전용 항목 | 736과 다른 행이다. 번호가 연속이라는 이유로 같은 규칙이거나 이전 패턴을 대체했다고 쓰지 않는다. |
| 738 | 738은 유니코드 표기가 붙은 RSC 원격 코드 실행 (3) 항목이다. | 문자 표현 미확인 | 전용 항목이다. 실제 요청의 표현이 어떻게 바뀌었는지는 보관본과 수집 이력에서 확인한다. |
| 2248 | 2248은 기존 JavaScript 서버 측 템플릿 주입 항목이다. | 범용 항목으로 변경 | 다른 템플릿 입력에도 관련될 수 있다. 이 번호 하나로 React2Shell을 특정할 수 없다. |

## 직접 재현하기

저장소 루트에서 `requirements-dev.txt`의 편집용 의존성을 설치한 환경으로 실행한다. 지식과 사건 자료 모두 로컬에서 읽으며 실제 장비나 외부 API를 호출하지 않는다.

```sh
python3 compare_vendors.py
python3 compare_vendors.py --case X3 --json
python3 knowledge.py call trace_basis '{"id":"RSC-10","waf_vendor":"PIOLINK","cve":"CVE-2025-55182"}'
python3 -m unittest discover -s tests
```

[비교 실행 코드](../compare_vendors.py)는 에이전트가 직접 호출한 결과와 worker가 사전 조회한 근거 경로 및 출처가 일치하는지 확인한다. 출력의 `public_basis`는 공개 근거의 종류이며 탐지 정확도나 제품 우열을 뜻하지 않는다.
