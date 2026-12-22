---
id: SQLI-3
level: L2
type: knowledge
domain: cybersecurity
tags: [취약점 원리]
topic: SQLI
origin: public_summary
topic_folder: sql-injection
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
version: 0.11.0
updated: '2026-12-22'
---

# 외부 입력이 SQL 구문을 바꾸는 조건과 매개변수의 역할

외부 입력이 SQL 명령의 구조를 변경할 때 발생하는 문제다. 데이터 값을 매개변수로 전달하는 방식과 열 이름, 정렬 방향을 미리 정한 값으로 고르는 방식은 역할이 다르다.

## 근거와 출처

- [SQLI-8 / HTTP 입력만으로 SQL 실행을 확인할 수 없는 이유](../../../L1/cybersecurity/sql-injection/facts/http-입력과-sql-실행-기록.md)
- [CVE-2023-34362 / MOVEit Transfer SQL 삽입의 영향 제품과 버전 (CVE-2023-34362)](../../../L1/cybersecurity/sql-injection/vulnerability-advisory/moveit-transfer-cve-2023-34362-영향-범위.md)
- [CWE-89 / CWE-89 / 5.1](../../../sources/CWE-89.md)
- [OWASP-SQL / SQL Injection Prevention](../../../sources/OWASP-SQL.md)
