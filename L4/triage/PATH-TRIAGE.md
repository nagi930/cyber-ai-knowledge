---
id: PATH-TRIAGE
level: L4
type: 관제 절차
topic: PATH
origin: proposed
task: triage
basis:
- PATH-DECIDE
- PATH-EXCEPT
source_ids: []
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# 경로 탐색 / 관제 절차

관제 담당자가 URL 경로와 쿼리 인수를 구분한다. 서비스 담당자가 실제 기준 디렉터리와 접근 정책을 확인한다. 요청 시도와 접근 결과를 따로 기록하고 내부 매핑을 모르면 확인 요청 또는 보류 사유를 남긴다.

## 근거와 출처

- [PATH-DECIDE / 경로 탐색 / 요청을 구분하는 근거](../../L3/PATH-DECIDE.md)
- [PATH-EXCEPT / 경로 탐색 / 오판하기 쉬운 경우](../../L3/PATH-EXCEPT.md)
