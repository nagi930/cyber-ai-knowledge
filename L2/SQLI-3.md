---
id: SQLI-3
level: L2
type: 취약점 원리
topic: SQLI
origin: public_summary
attack: SQL 삽입
aliases:
- SQLi
- SQL Injection
- SQL 인젝션
- SQL 삽입
- CWE-89
basis:
- SQLI-8
- CVE-2023-34362
source_ids:
- CWE-89
- OWASP-SQL
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# SQL 삽입 / 취약점 원리

외부 입력이 SQL 명령의 구조를 변경할 때 발생하는 문제다. 데이터 값을 매개변수로 전달하는 방식과 열 이름, 정렬 방향을 미리 정한 값으로 고르는 방식은 역할이 다르다.

## 근거와 출처

- [SQLI-8 / HTTP 입력과 실행된 SQL 사이의 경계](../L1/facts/SQLI-8.md)
- [CVE-2023-34362 / Progress MOVEit Transfer / CVE-2023-34362](../L1/cve/CVE-2023-34362.md)
- [CWE-89 / CWE-89 / 5.1](../sources/CWE-89.md)
- [OWASP-SQL / SQL Injection Prevention](../sources/OWASP-SQL.md)
