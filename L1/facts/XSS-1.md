---
id: XSS-1
level: L1
type: 규칙 식별
topic: XSS
origin: public_summary
waf_vendor: AWS WAF
basis: []
source_ids:
- AWS-BASE
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# AWS WAF의 XSS 검사 위치

AWSManagedRulesCommonRuleSet에서 CrossSiteScripting_BODY는 본문, CrossSiteScripting_QUERYARGUMENTS는 쿼리 인수 값을 검사한다.

## 근거와 출처

- [AWS-BASE / Baseline rule groups / Known bad inputs, Core rule set](../../sources/AWS-BASE.md)
