---
id: demo-xss-001
type: 합성 비교 사례
topic: XSS
group_id: demo-xss-001
synthetic: true
fixed:
  vendor: AWS WAF
  group: AWSManagedRulesCommonRuleSet
  signature: CrossSiteScripting_BODY
  action: D
vary: 동일 요청에서 보관된 원문의 범위
variants:
- "POST /editor/articles HTTP/1.1\r\nHost: training.example\r\nContent-Type: application/json\r\n\r\n{\"format\":\"rich-text\",\"title\":\"교육\
  \ 안내\",\"body\":\"<strong>월요일 개강</strong>\"}"
- <strong>월요일 개강</strong>
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# 크로스 사이트 스크립팅 / 동일 요청에서 보관된 원문의 범위

동일 요청에서 보관된 원문의 범위만 변경한다. 두 변형은 같은 사건 그룹에 속한다. 실제 고객에게서 수집한 기록은 포함하지 않는다.
