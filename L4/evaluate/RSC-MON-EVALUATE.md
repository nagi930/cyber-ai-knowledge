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
version: 0.10.0
updated: '2026-12-22'
---

# 모니터랩 분석의 패턴 출처, 판본과 조치 검증

제출된 분석에서 **패턴 번호를 처음 인용한 위치와 그 번호로 내린 결론**을 대조한다. `RSC-11`의 MONITORAPP 경로 또는 사전 조회 자료에서 `RSC-MON-CHECK`의 조건을 읽고 근거가 공개 자료인지 사건 기록인지 구분한다.

## 보고서의 인용 범위

- `read_source` 또는 제공된 출처에서 보고서의 번호와 명칭을 대조한다. 같은 원문의 언어별 판본을 별개 장비의 관측으로 셌다면 근거 수와 독립성 평가를 고친다. (`RSC-MON-SCOPE`)
- 2248을 RSC 전용이라고 표현했는지 확인한다. 기존 범용 패턴이라는 범위를 적용하되 다른 증거로 확인한 요청의 성격은 별도로 평가한다. (`RSC-MON-2248`)
- 738의 표기로 실제 원본의 변환이나 사용자의 의도까지 귀속했다면 보관본과 변환 기록이 해당 주장을 지지하는지 확인한다. (`RSC-MON-738`)

## 현장 관측의 검증

인용한 설명서가 해당 설치 형태와 판본에 맞는지 확인한다. CVE를 조회할 수 있다는 사양, 조회 결과, 당시 활성화 여부와 요청별 조치가 각각 어떤 자료에서 나왔는지 찾는다. 서로 다른 판본의 화면과 기능을 결합했다면 입증되지 않은 단계부터 교정한다. (`RSC-MON-LOG`)

실제 조치가 요청 단위로만 주어지면 특정 패턴에 대한 귀속을 검토한다. 운영 환경의 실행을 언급했다면 동일 요청에 연결된 운영 결과를 따로 확인한다. 원래 문장, 근거 위치, 수정 범위와 필요한 후속 기록을 남긴다. 검증할 수 없는 부분은 근거가 있는 판단과 나눠 기록한다.

## 근거와 출처

- [RSC-MON-CHECK / 모니터랩 패턴 번호의 출처와 차단 사유 판정 기준](../../L3/RSC-MON-CHECK.md)
- [RSC-MON-SCOPE / 모니터랩의 공개 패턴 번호와 제품별 적용 범위](../../L1/facts/RSC-MON-SCOPE.md)
- [RSC-MON-LOG / AIWAF-VE의 요청별 조치와 AIWAAP-VE의 패턴별 CVE 조회 범위](../../L1/facts/RSC-MON-LOG.md)
- [RSC-MON-2248 / 모니터랩 보고서 2248 / 기존 JavaScript 서버 측 템플릿 주입 패턴](../../L1/facts/RSC-MON-2248.md)
- [RSC-MON-738 / 모니터랩 보고서 738 / 유니코드 표기의 의미와 한계](../../L1/facts/RSC-MON-738.md)
