---
id: XSS-3
level: L2
type: 취약점 원리
topic: XSS
origin: public_summary
attack: 크로스 사이트 스크립팅
aliases:
- XSS
- Cross-site scripting
- 크로스 사이트 스크립팅
- CWE-79
basis:
- XSS-8
- CVE-2026-64638
source_ids:
- CWE-79
- OWASP-XSS
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# 크로스 사이트 스크립팅 / 취약점 원리

입력이 브라우저에서 텍스트, HTML, 스크립트 중 무엇으로 해석되는지에 따라 위험이 달라진다. HTML 편집을 허용하는 기능에서는 필요한 서식을 남기면서 위험한 요소를 정제하는 과정이 중요하다.

## 근거와 출처

- [XSS-8 / 입력과 웹 페이지 출력의 경계](../L1/facts/XSS-8.md)
- [CVE-2026-64638 / WordPress / CVE-2026-64638](../L1/cve/CVE-2026-64638.md)
- [CWE-79 / CWE-79 / 5.1](../sources/CWE-79.md)
- [OWASP-XSS / Cross Site Scripting Prevention](../sources/OWASP-XSS.md)
