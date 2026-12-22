---
id: XSS-1
level: L1
type: knowledge
domain: cybersecurity
tags: [규칙 식별]
topic: XSS
origin: public_summary
waf_vendor: AWS WAF
basis: []
source_ids:
- AWS-BASE
status: draft
version: 0.11.0
updated: '2026-12-22'
---

# AWS WAF의 XSS 검사 위치와 본문 및 쿼리 인수의 구분

AWSManagedRulesCommonRuleSet에서 CrossSiteScripting_BODY는 본문, CrossSiteScripting_QUERYARGUMENTS는 쿼리 인수 값을 검사한다.

## 근거와 출처

- [AWS-BASE / Baseline rule groups / Known bad inputs, Core rule set](../../../../sources/AWS-BASE.md)
