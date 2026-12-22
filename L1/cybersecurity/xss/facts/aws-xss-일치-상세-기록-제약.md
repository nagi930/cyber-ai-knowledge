---
id: XSS-2
level: L1
type: knowledge
domain: cybersecurity
tags: [수집 범위]
topic: XSS
origin: public_summary
waf_vendor: AWS WAF
basis: []
source_ids:
- AWS-BASE
- AWS-LOG
status: draft
version: 0.11.0
updated: '2026-12-22'
---

# AWS WAF 기본 규칙 그룹 2.0에서 XSS 일치 상세가 기록되지 않는 범위

AWS의 `AWSManagedRulesCommonRuleSet` 2.0에서는 요청 본문을 검사하는 `CrossSiteScripting_BODY`와 쿼리 인수 값을 검사하는 `CrossSiteScripting_QUERYARGUMENTS`의 일치 상세가 로그에 기록되지 않는다. 이 제약을 다른 버전에 일괄 적용하지 않는다.

## 근거와 출처

- [AWS-BASE / Baseline rule groups / Known bad inputs, Core rule set](../../../../sources/AWS-BASE.md)
- [AWS-LOG / Log fields / ruleGroupList, ruleMatchDetails, oversizeFields](../../../../sources/AWS-LOG.md)
