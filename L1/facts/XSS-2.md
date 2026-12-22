---
id: XSS-2
level: L1
type: 수집 범위
topic: XSS
origin: public_summary
waf_vendor: AWS WAF
basis: []
source_ids:
- AWS-BASE
- AWS-LOG
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# 버전 2.0에서 일치 상세가 없는 경우

AWS 문서상 이 그룹의 버전 2.0에서는 위 두 규칙의 일치 상세가 로그에 채워지지 않는다. 이 제약을 다른 버전에 일괄 적용하지 않는다.

## 근거와 출처

- [AWS-BASE / Baseline rule groups / Known bad inputs, Core rule set](../../sources/AWS-BASE.md)
- [AWS-LOG / Log fields / ruleGroupList, ruleMatchDetails, oversizeFields](../../sources/AWS-LOG.md)
