---
id: SSRF-TRIAGE
level: L4
type: 관제 절차
topic: SSRF
origin: proposed
task: triage
basis:
- SSRF-DECIDE
- SSRF-EXCEPT
source_ids: []
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# 서버 측 요청 위조 / 관제 절차

관제 담당자는 해당 필드의 역할과 공개된 규칙의 검사 위치를 대조한다. 서비스 담당자에게 기능의 허용 목적지를 확인한다. 서버 동작이 쟁점이면 같은 요청과 연결된 승인된 송신 기록을 요청하고, 확보하지 못하면 그 한계를 남긴다.

## 근거와 출처

- [SSRF-DECIDE / 서버 측 요청 위조 / 요청을 구분하는 근거](../../L3/SSRF-DECIDE.md)
- [SSRF-EXCEPT / 서버 측 요청 위조 / 오판하기 쉬운 경우](../../L3/SSRF-EXCEPT.md)
