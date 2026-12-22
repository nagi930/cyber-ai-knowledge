---
id: SQLI-1
level: L1
type: knowledge
domain: cybersecurity
tags: [규칙 식별]
topic: SQLI
origin: public_summary
waf_vendor: AWS WAF
basis: []
source_ids:
- AWS-SQL
status: draft
version: 0.11.0
updated: '2026-12-22'
---

# AWS WAF의 SQL 삽입 검사 위치와 쿼리 인수 및 본문의 구분

AWSManagedRulesSQLiRuleSet에서 SQLi_QUERYARGUMENTS는 쿼리 인수 값, SQLi_BODY는 요청 본문을 검사한다. 같은 이름의 필드가 두 위치에 있어도 일치 위치를 옮겨 해석할 수 없다.

## 근거와 출처

- [AWS-SQL / Use-case specific rule groups / SQL database](../../../../sources/AWS-SQL.md)
