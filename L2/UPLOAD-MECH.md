---
id: UPLOAD-MECH
level: L2
type: 취약점 원리
topic: UPLOAD
origin: public_summary
attack: 파일 업로드
aliases:
- File Upload
- 위험한 파일 업로드
- CWE-434
- 파일 전송
basis:
- UPLOAD-FACT
- CVE-2023-50164
- CVE-2024-53677
source_ids:
- CWE-434
- OWASP-UPLOAD
- STRUTS-067
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# 파일 업로드 / 처리 경계

업로드는 파일을 받는 단계, 이름과 저장 경로를 정하는 단계, 저장된 파일을 처리하는 단계로 나뉜다. 허용 형식 검증과 저장 경로 검증은 서로 다른 문제를 다룬다.

## 근거와 출처

- [UPLOAD-FACT / 파일 형식과 저장 위치의 구분](../L1/facts/UPLOAD-FACT.md)
- [CVE-2023-50164 / Apache Struts / CVE-2023-50164](../L1/cve/CVE-2023-50164.md)
- [CVE-2024-53677 / Apache Struts / CVE-2024-53677](../L1/cve/CVE-2024-53677.md)
- [CWE-434 / CWE-434 / 5.1](../sources/CWE-434.md)
- [OWASP-UPLOAD / File Upload Cheat Sheet](../sources/OWASP-UPLOAD.md)
- [STRUTS-067 / Struts S2-067](../sources/STRUTS-067.md)
