---
id: demo-sqli-001
type: 합성 비교 사례
topic: SQLI
group_id: demo-sqli-001
synthetic: true
fixed:
  vendor: AWS WAF
  group: AWSManagedRulesSQLiRuleSet
  request: "POST /courses/search?q=SQL+Basics HTTP/1.1\r\nHost: training.example\r\nContent-Type: application/x-www-form-urlencoded\r\n\r\nq=SQL+Basics&category=database"
  action: D
vary: 시그니처 이름
variants:
- SQLi_QUERYARGUMENTS
- SQLi_BODY
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# SQL 삽입 / 시그니처 이름

시그니처 이름만 변경한다. 두 변형은 같은 사건 그룹에 속한다. 실제 고객에게서 수집한 기록은 포함하지 않는다.
