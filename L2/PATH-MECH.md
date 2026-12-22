---
id: PATH-MECH
level: L2
type: 취약점 원리
topic: PATH
origin: public_summary
attack: 경로 탐색
aliases:
- Path Traversal
- Directory Traversal
- 경로 조작
- CWE-22
- LFI
- 로컬 파일 포함
basis:
- PATH-FACT
- CVE-2021-41773
- CVE-2021-42013
source_ids:
- CWE-22
- OWASP-PATH
- HTTPD
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# 경로 탐색 / 처리 경계

서비스는 입력에서 경로를 구성하고 정규화한 뒤 허용된 저장 위치와 비교한다. 의미가 같은 문자열이어도 미리보기 문서의 텍스트인지 파일 선택 경로인지에 따라 접근 범위에 미치는 영향이 달라진다.

## 근거와 출처

- [PATH-FACT / 파일 접근 범위를 판단하는 기준](../L1/facts/PATH-FACT.md)
- [CVE-2021-41773 / Apache HTTP Server / CVE-2021-41773](../L1/cve/CVE-2021-41773.md)
- [CVE-2021-42013 / Apache HTTP Server / CVE-2021-42013](../L1/cve/CVE-2021-42013.md)
- [CWE-22 / CWE-22 / 5.1](../sources/CWE-22.md)
- [OWASP-PATH / Path Traversal](../sources/OWASP-PATH.md)
- [HTTPD / HTTP Server 2.4 보안 공지](../sources/HTTPD.md)
