---
id: RSC-2
level: L1
type: 규칙 식별
topic: RSC
origin: public_summary
waf_vendor: AWS WAF
basis: []
source_ids:
- AWS-BASE
- AWS-LOG
- AWS-SIZE
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# AWS WAF의 React 본문 검사와 상세 기록

AWSManagedRulesKnownBadInputsRuleSet의 ReactJSRCE_BODY는 요청 본문에서 CVE-2025-55182 관련 패턴을 검사한다. 본문 한도를 넘으면 Continue 정책으로 범위 안의 내용만 검사한다. AWS WAF의 ruleMatchDetails는 SQL 삽입과 XSS를 검사하는 규칙에서만 제공된다.

## 근거와 출처

- [AWS-BASE / Baseline rule groups / Known bad inputs, Core rule set](../../sources/AWS-BASE.md)
- [AWS-LOG / Log fields / ruleGroupList, ruleMatchDetails, oversizeFields](../../sources/AWS-LOG.md)
- [AWS-SIZE / Oversize handling options](../../sources/AWS-SIZE.md)
