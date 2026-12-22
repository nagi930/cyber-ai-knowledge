---
id: SQLI-6
level: L4
type: 관제 절차
topic: SQLI
origin: proposed
task: triage
basis:
- SQLI-4
- SQLI-5
source_ids: []
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# SQL 삽입 / 관제 절차

관제 담당자가 쿼리와 본문을 나눠 일치 필드를 확인한다. 필요한 경우 서비스 담당자에게 값의 용도와 허용 형식을 확인한다. 원문 위치와 정상 용도 또는 공격 동작을 설명할 수 있으면 검토를 마치고, 불명확하면 부족한 정보와 재검토 조건을 남긴다.

## 근거와 출처

- [SQLI-4 / SQL 삽입 / 판단 기준](../../L3/SQLI-4.md)
- [SQLI-5 / SQL 삽입 / 반례](../../L3/SQLI-5.md)
