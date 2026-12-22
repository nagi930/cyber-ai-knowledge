---
id: RSC-10
level: L4
type: 관제 절차
topic: RSC
origin: proposed
task: triage
basis:
- RSC-3
- RSC-4
- RSC-8
- RSC-9
source_ids: []
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# React2Shell / 관제 절차

관제 담당자가 요청 ID와 시각을 대조한다. 정책 담당자가 전체 규칙 ID, 정책 버전, 수집 시작 시각을 확인한다. 수집 전이면 해당 저장소의 반복 조회를 멈추고 승인된 별도 원문을 찾는다. 확보하지 못하면 누락 사유와 재검토 조건을 적어 검토자에게 인계한다.

## 근거와 출처

- [RSC-3 / Cloudflare 일치 문자열의 보관 범위](../../L1/facts/RSC-3.md)
- [RSC-4 / 검사 크기 확대와 같은 날의 후속 정정](../../L1/facts/RSC-4.md)
- [RSC-8 / React2Shell / 판단 기준](../../L3/RSC-8.md)
- [RSC-9 / React2Shell / 반례](../../L3/RSC-9.md)
