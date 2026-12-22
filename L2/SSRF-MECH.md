---
id: SSRF-MECH
level: L2
type: 취약점 원리
topic: SSRF
origin: public_summary
attack: 서버 측 요청 위조
aliases:
- SSRF
- Server-Side Request Forgery
- CWE-918
- 서버 요청 위조
basis:
- SSRF-FACT
- CVE-2021-26855
source_ids:
- CWE-918
- OWASP-SSRF
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# 서버 측 요청 위조 / 처리 경계

서버가 사용자가 지정한 주소로 요청하는 기능에서 목적지 검증이 불충분하면 허용되지 않은 곳에 접근할 수 있다. 클라이언트가 제출한 주소, 서버가 실제 접속한 목적지, 응답을 전달한 대상은 따로 확인해야 한다.

## 근거와 출처

- [SSRF-FACT / 서버가 URL을 소비하는 기능](../L1/facts/SSRF-FACT.md)
- [CVE-2021-26855 / Microsoft Exchange Server / CVE-2021-26855](../L1/cve/CVE-2021-26855.md)
- [CWE-918 / CWE-918 / 5.1](../sources/CWE-918.md)
- [OWASP-SSRF / Server Side Request Forgery Prevention](../sources/OWASP-SSRF.md)
