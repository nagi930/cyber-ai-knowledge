---
id: SQLI-2
level: L1
type: knowledge
domain: cybersecurity
tags: [수집 범위]
topic: SQLI
origin: public_summary
waf_vendor: AWS WAF
basis: []
source_ids:
- AWS-SQL
- AWS-LOG
- AWS-SIZE
status: draft
version: 0.11.0
updated: '2026-12-22'
---

# AWS WAF에서 SQL 삽입 검사 한도를 넘은 요청 본문의 처리

SQLi_BODY가 본문 한도를 초과한 경우 Continue 정책으로 한도 안의 내용만 검사한다. oversizeFields에는 검사 대상 중 한도를 넘은 필드가 기록된다.

## 근거와 출처

- [AWS-SQL / Use-case specific rule groups / SQL database](../../../../sources/AWS-SQL.md)
- [AWS-LOG / Log fields / ruleGroupList, ruleMatchDetails, oversizeFields](../../../../sources/AWS-LOG.md)
- [AWS-SIZE / Oversize handling options](../../../../sources/AWS-SIZE.md)
