---
id: XSS-8
level: L1
type: 영향 범위
topic: XSS
origin: public_summary
basis: []
source_ids:
- CWE-79
- AWS-BASE
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# 입력과 웹 페이지 출력의 경계

CWE-79의 판단 대상에는 입력이 반영되는 웹 페이지 출력이 포함된다. AWS WAF 본문 규칙의 입력은 클라이언트가 보낸 요청 본문이다.

## 근거와 출처

- [CWE-79 / CWE-79 / 5.1](../../sources/CWE-79.md)
- [AWS-BASE / Baseline rule groups / Known bad inputs, Core rule set](../../sources/AWS-BASE.md)
