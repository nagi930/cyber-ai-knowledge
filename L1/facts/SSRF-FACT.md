---
id: SSRF-FACT
level: L1
type: 영향 범위
topic: SSRF
origin: public_summary
basis: []
source_ids:
- CWE-918
- OWASP-SSRF
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# 서버가 URL을 소비하는 기능

사용자가 제공한 이미지 주소를 서버에서 가져오는 프로필 기능은 정상적인 서버 측 요청 사례다. URL을 받아 저장하는 작업과 서버에서 실제로 자원을 가져오는 작업은 구분해야 한다.

## 근거와 출처

- [CWE-918 / CWE-918 / 5.1](../../sources/CWE-918.md)
- [OWASP-SSRF / Server Side Request Forgery Prevention](../../sources/OWASP-SSRF.md)
