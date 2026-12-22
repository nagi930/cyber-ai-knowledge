---
id: AWS-SQLI-BODY
level: L1
type: waf-signature
domain: cybersecurity
topic: SQLI
origin: public_summary
waf_vendor: AWS WAF
group: AWSManagedRulesSQLiRuleSet
signature: SQLi_BODY
field: 요청 본문
cves: []
basis: []
source_ids:
- AWS-SQL
- AWS-SIZE
status: draft
version: 0.11.0
updated: '2026-12-22'
---

# AWS WAF의 SQL 삽입 패턴 검사 범위 (요청 본문)

**검사 대상**  요청 본문

`SQLi_BODY` 규칙은 SQL 삽입 관련 패턴을 검사한다. 같은 단어가 다른 필드에 있더라도 일치 위치를 옮겨 해석할 수 없다. 본문 한도 초과 시 Continue 정책에 따라 범위 안의 값만 검사한다.

## 근거와 출처

- [AWS-SQL / Use-case specific rule groups / SQL database](../../../../sources/AWS-SQL.md)
- [AWS-SIZE / Oversize handling options](../../../../sources/AWS-SIZE.md)
