---
id: UPLOAD-FACT
level: L1
type: 영향 범위
topic: UPLOAD
origin: public_summary
basis: []
source_ids:
- CWE-434
- OWASP-UPLOAD
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# 파일 형식과 저장 위치의 구분

클라이언트가 선언한 MIME 유형만으로는 파일의 실제 형식을 검증할 수 없다. 허용한 형식, 저장 시 이름 부여, 서비스가 파일을 읽고 처리하는 위치가 각각 확인 대상이다.

## 근거와 출처

- [CWE-434 / CWE-434 / 5.1](../../sources/CWE-434.md)
- [OWASP-UPLOAD / File Upload Cheat Sheet](../../sources/OWASP-UPLOAD.md)
