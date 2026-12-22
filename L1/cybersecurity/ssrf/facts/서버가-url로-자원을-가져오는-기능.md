---
id: SSRF-FACT
level: L1
type: knowledge
domain: cybersecurity
tags: [영향 범위]
topic: SSRF
origin: public_summary
basis: []
source_ids:
- CWE-918
- OWASP-SSRF
status: draft
version: 0.11.0
updated: '2026-12-22'
---

# 사용자가 입력한 URL로 서버가 자원을 가져오는 기능

`OWASP-SSRF`의 `Context`에는 사용자가 프로필 이미지 주소를 입력하고 애플리케이션이 대신 이미지를 가져오는 예가 있다. 입력한 주소가 서버의 작업 대상이 되는 기능이 실제로 존재한다는 근거다. 특정 서비스의 필드가 이 방식이라는 근거는 해당 서비스의 처리 명세에서 찾아야 한다.

`CWE-918`의 `Description`은 서버가 주소를 받아 자원을 가져올 때 요청이 의도한 대상에 전달되는지 충분히 보장하지 못하는 문제를 설명한다. `OWASP-SSRF`의 `Cases`는 목적지를 미리 한정할 수 있는 서비스와 다양한 외부 목적지를 허용해야 하는 서비스를 구분한다.

따라서 공개 자료로는 해당 기능에서 주소 제출을 어디까지 허용하는지 알 수 없다. 적용 정책의 범위와 예외가 따로 필요하다. 요청 필드의 값만으로 같은 작업에서 실제 연결이나 응답 전달이 있었는지도 확인할 수 없다.

## 근거와 출처

- [CWE-918 / CWE-918 / 5.1](../../../../sources/CWE-918.md)
- [OWASP-SSRF / Server Side Request Forgery Prevention](../../../../sources/OWASP-SSRF.md)
