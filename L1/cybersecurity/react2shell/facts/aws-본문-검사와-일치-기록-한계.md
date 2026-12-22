---
id: RSC-2
level: L1
type: knowledge
domain: cybersecurity
tags: [규칙 식별]
topic: RSC
origin: public_summary
waf_vendor: AWS WAF
basis: []
source_ids:
- AWS-BASE
- AWS-LOG
- AWS-SIZE
status: draft
version: 0.11.0
updated: '2026-12-22'
---

# AWS WAF의 React2Shell 본문 검사와 일치 상세 기록의 한계

AWSManagedRulesKnownBadInputsRuleSet의 ReactJSRCE_BODY는 요청 본문에서 CVE-2025-55182 관련 패턴을 검사한다. 본문 한도를 넘으면 Continue 정책으로 범위 안의 내용만 검사한다. AWS WAF의 ruleMatchDetails는 SQL 삽입과 XSS를 검사하는 규칙에서만 제공된다.

## AWS 로그를 읽을 때 서로 다른 질문

| 근거 | 확인할 항목 | 해석 한계 |
| --- | --- | --- |
| `AWS-BASE`의 Known bad inputs | 등록된 규칙 그룹과 본문 규칙명이 일치하는가? | 개별 요청의 본문 내용, 대상 서버 구성, 공격 성공은 알려 주지 않는다. |
| `AWS-LOG`의 `ruleGroupList`와 `ruleMatchDetails` | 그룹과 내부 규칙을 구분할 자료가 있는가? | 이 본문 규칙에서 SQL 삽입이나 XSS처럼 상세 문자열이 남을 것을 전제로 삼을 수 없다. |
| `AWS-LOG`의 `oversizeFields` | 검사 대상 필드 중 한도를 넘은 것이 있는가? | 검사하지 않은 필드는 커도 목록에 없을 수 있다. 항목 부재로 전체 요청의 검사나 저장을 입증할 수 없다. |
| `AWS-SIZE`의 `Continue` | 어느 리소스와 검사 상한이 적용됐는가? | 범위 안의 내용으로 계속 평가한다. 상한을 넘긴 원문 전체가 검사됐다는 의미는 아니다. |

예를 들어 그룹과 `ReactJSRCE_BODY`만 일치하는 경보에서는 본문을 확인할 이유가 생긴다. 별도 보관소에서 같은 요청의 본문을 확보해도 WAF가 일치한 정확한 위치까지 식별됐다고 쓸 수는 없다. 별도 자료에서 직접 확인한 동작과 WAF가 확인한 범위를 구분해 인용한다.

## 근거와 출처

- [AWS-BASE / Baseline rule groups / Known bad inputs, Core rule set](../../../../sources/AWS-BASE.md)
- [AWS-LOG / Log fields / ruleGroupList, ruleMatchDetails, oversizeFields](../../../../sources/AWS-LOG.md)
- [AWS-SIZE / Oversize handling options](../../../../sources/AWS-SIZE.md)
