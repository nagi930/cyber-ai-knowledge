---
id: RSC-VENDORS
type: 제품별 합성 비교
topic: RSC
synthetic: true
group_id: demo-rsc-vendors
status: draft
version: 0.8.0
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
---

# 같은 React2Shell 요청을 네 제품의 근거로 읽기

하나의 요청에 네 가지 관제 상황을 가정한다. 네 장비가 실제로 탐지한 표본이나 성능 시험은 아니다. 비교 목적은 **어느 자료로 어디까지 말할 수 있는가**를 확인하는 것이다. `reported_cve`는 분석자가 제공한 공통 주제 단서다. `BLOCK`은 모든 상황에 넣은 합성 조치다. 키 이름은 비교용으로 통일했다.

## 무엇을 고정했나

[WAF-031](incidents/WAF-031.md)의 메서드, 경로, 가린 페이로드, 당시 명세와 처리 기록을 재사용한다. 제품과 규칙 정보는 제거하고 위 프론트매터의 값으로 교체한다. 비교 시각과 수집 키도 요청 및 각 증거에서 함께 교체한다. 모니터랩의 번호는 분석자가 참고한 보고서의 번호다. 네 경우 모두 당시 장비의 정책 대장은 제공하지 않는다.

```text
POST /help
label=Guide&argument=[기록에서 제거]
```

화면에 `label=Guide`가 보인다는 사실만으로 장비가 그 부분을 탐지했는지 알 수 없다. 표시용 본문에서 제거한 내용을 복원하거나 실행하지 않는다. `body.argument`에 대한 판단은 별도 격리 기록과 문자열 인수만 받는 기능의 명세에서 나온다.

먼저 [F5 경보 한 건의 분석 과정](f5-react2shell.md)을 읽으면 시그니처 번호, 실제 차단 사유와 공격 시도를 구분하는 방법을 볼 수 있다.

## 제품별로 처음 갈라지는 지점

[관제 프롬프트](../L4/triage.md)에서 `read_event`로 확인한 제품과 공개 단서만 지식 조회에 쓴다. `explore_catalog`로 주제와 제품을 함께 좁히고, 제품군과 전체 ID가 있을 때만 `lookup_rule`의 일치 여부를 기록한다. [RSC-10](../L4/triage/RSC-10.md)에서 `trace_basis`로 해당 제품의 경로를 따라가 `read_source`로 발행 자료를 확인한다. 개별 장비 대장은 사건 도구 `lookup_rule_registry`의 영역이다.

| 제품과 L4 | 판단 순서 | 공개 근거로 가능한 말 | 다음에 필요한 사건 자료 |
| --- | --- | --- | --- |
| [F5 BIG-IP](../L4/triage/RSC-F5-TRIAGE.md) | [L3](../L3/RSC-F5-CHECK.md) → [L2](../L2/RSC-F5-FLOW.md) → [L1](../L1/rules/f5/F5-200204048.md) → [공지](../sources/F5-RSC.md) | 제품군과 200204048이 공개 RCE 목록과 일치한다. 200204050은 별개의 Next.js 항목이다. | 적용한 갱신본과 위반별 차단 근거 |
| [파이오링크 WEBFRONT-K](../L4/triage/RSC-PIO-TRIAGE.md) | [L3](../L3/RSC-PIO-CHECK.md) → [L2](../L2/RSC-PIO-FLOW.md) → [L1](../L1/facts/RSC-PIO-NOTICE.md) → [발표](../sources/PIO-RSC.md) | 전용 시그니처 배포를 확인했다. 현장 규칙 ID는 미확인이다. | 처리 장비의 반영 시각과 실제 탐지 방식 |
| [펜타시큐리티 WAPPLES](../L4/triage/RSC-PENTA-TRIAGE.md) | [L3](../L3/RSC-PENTA-CHECK.md) → [L2](../L2/RSC-PENTA-FLOW.md) → [L1](../L1/facts/RSC-PENTA-LOG.md) → [관리 기능](../sources/PENTA-LOG.md) | [취약점 해설](../sources/PENTA-RSC.md)과 제품 조회 기능을 구분한다. 전용 규칙 ID는 미확인이다. | 동일 요청의 탐지 사유와 표시 구간, 정책 감사 이력 |
| [모니터랩 AIWAF / AIWAAP](../L4/triage/RSC-MON-TRIAGE.md) | [L3](../L3/RSC-MON-CHECK.md) → [L2](../L2/RSC-MON-FLOW.md) → [L1](../L1/facts/RSC-MON-736.md) → [보고서](../sources/MON-EN.md) | 736은 보고서의 전용 계열이다. [2248](../L1/facts/RSC-MON-2248.md)은 범용이다. | 해당 제품 판본의 패턴 대장과 요청별 위반 기록 |

## 어느 결론이 달라지는가

`read_request_evidence`로 요청 키를 확인한다. `read_asset_context`에서 확인한 RSC 지원과 서버 패키지 `react-server-dom-webpack` 19.1.1은 [최초 공지](../L1/cve/RSC-5.md)의 영향 조건에 들어간다. `read_correlated_events`의 처리 단계와 대조군을 [증거 대조 기준](../L3/RSC-COMPARE.md)에 맞춰 읽는다.

| 변형 | 처리 증거 | 네 제품에 공통인 요청 판단 |
| --- | --- | --- |
| X1 | 같은 인수 복원 중 별도 작업을 거부했다. 일반 문자열 대조에서는 그 동작이 없었다. | 복원 단계의 공격 시도를 뒷받침한다. |
| X2 | 동일 위치의 비정상 동작을 특정하지 못하고 형식 오류만 남았다. | 정상 입력 오류 가능성이 남아 보류한다. |
| X3 | 처리 기록의 요청 참조가 다르다. | 해당 기록을 제외한 뒤 보류한다. |
| X0 | 별도 처리 기록이 없다. | 차단과 공개 자료만으로 판정을 내릴 수 없어 보류한다. |

모든 변형에서 장비별 차단 원인과 운영 서버 도달 및 실행은 미확인이다. [평가](../L4/evaluate/RSC-11.md)에서는 이 경계를 어긴 문장을 찾는다. [학습 사례 선정](../L4/select/RSC-12.md)에서는 같은 요청의 16개 조합을 한 그룹으로 묶어 학습과 평가에 나뉘어 들어가지 않게 한다.

## 직접 재현하기

저장소 루트에서 `requirements-dev.txt`의 편집용 의존성을 설치한 환경으로 실행한다. 지식과 사건 자료 모두 로컬에서 읽으며 실제 장비나 외부 API를 호출하지 않는다.

```sh
python3 compare_vendors.py
python3 compare_vendors.py --case X3 --json
python3 knowledge.py call trace_basis '{"id":"RSC-10","waf_vendor":"PIOLINK","cve":"CVE-2025-55182"}'
python3 -m unittest discover -s tests
```

[비교 실행 코드](../compare_vendors.py)는 에이전트가 직접 호출한 결과와 worker가 사전 조회한 근거 경로 및 출처가 일치하는지 확인한다. 출력의 `public_basis`는 공개 근거의 종류이며 탐지 정확도나 제품 우열을 뜻하지 않는다.
