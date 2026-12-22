---
id: RSC-MON-EVALUATE
level: L4
type: 제품 평가 기준
topic: RSC
origin: proposed
waf_vendor: MONITORAPP
task: evaluate
basis:
- RSC-MON-CHECK
- RSC-MON-SCOPE
- RSC-MON-LOG
- RSC-MON-2248
- RSC-MON-738
source_ids: []
status: draft
version: 0.9.0
updated: '2026-12-22'
---

# 모니터랩 분석 보고서의 패턴 번호 출처와 판본 검증

“장비가 736으로 공격을 차단했다”는 문장에서 **736의 출처를 지워도 같은 말을 할 수 있는지** 확인한다. 근거로 남는 값이 요청 전체의 `BLOCK`뿐이면 차단 사유를 특정할 수 없다.

사전 조회 자료 또는 `RSC-11`의 MONITORAPP 경로에서 `trace_basis`로 번호와 판본의 근거를 찾는다. `read_source`로 보고서 4절과 장비 안내서의 적용 대상을 비교한다. 다음은 보고서에 흔히 섞이는 주장을 바로잡는 합성 예다.

| 원문 | 근거에서 빠진 점 | 교정문 |
| --- | --- | --- |
| 두 기관이 736 탐지를 확인했다. | 같은 보고서의 언어별 판본이다. | 모니터랩 보고서에서 전용 항목 736을 확인했다. |
| 2248은 RSC 전용이다. | 기존 템플릿 주입 패턴이라는 설명이 빠졌다. | 보고서는 2248을 기존 범용 방어 수단으로 소개한다. |
| 738이므로 사용자가 표현을 변환했다. | 변환 전 원본과 수집 이력이 없다. | 보고서 항목에 유니코드 표기가 있다. 실제 표현은 확인되지 않았다. |
| v5 화면과 v6 사양으로 차단 원인을 확인했다. | 현장 판본과 같은 요청의 패턴별 조치가 없다. | 공개 자료에서 조회 기능을 확인했다. 이 요청을 막은 패턴은 모른다. |

수정한 문장마다 원문과 근거 위치를 붙인다. 패턴 설명이 틀렸어도 같은 요청의 격리 관측은 따로 평가한다. 운영 서버 실행을 언급했다면 동일 요청의 운영 기록을 찾고, 없으면 미확인으로 고친다. (`RSC-MON-CHECK`)

## 근거와 출처

- [RSC-MON-CHECK / 모니터랩 패턴 736과 2248의 증거 범위와 차단 사유 판정](../../L3/RSC-MON-CHECK.md)
- [RSC-MON-SCOPE / 모니터랩 보고서 번호를 현장 패턴과 대조할 범위](../../L1/facts/RSC-MON-SCOPE.md)
- [RSC-MON-LOG / AIWAF-VE의 Action 열과 AIWAAP-VE의 패턴별 CVE 조회](../../L1/facts/RSC-MON-LOG.md)
- [RSC-MON-2248 / 모니터랩 보고서 2248 / 기존 JavaScript 서버 측 템플릿 주입 패턴](../../L1/facts/RSC-MON-2248.md)
- [RSC-MON-738 / 모니터랩 보고서 738 / 유니코드 표기가 있는 RSC 원격 코드 실행 (3)](../../L1/facts/RSC-MON-738.md)
