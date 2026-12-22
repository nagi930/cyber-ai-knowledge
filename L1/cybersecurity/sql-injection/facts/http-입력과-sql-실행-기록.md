---
id: SQLI-8
level: L1
type: knowledge
domain: cybersecurity
tags: [영향 범위]
topic: SQLI
origin: public_summary
basis: []
source_ids:
- CWE-89
status: draft
version: 0.11.0
updated: '2026-12-22'
---

# HTTP 입력만으로 SQL 실행을 확인할 수 없는 이유

CWE-89의 `Description`은 외부 입력이 SQL 명령의 의미에 영향을 주는 경계를 다룬다. 받은 값이 명령의 일부가 되는지, 데이터로 바인딩되는지에 따라 같은 값도 다르게 처리된다.

요청 필드만으로 데이터베이스에 전달된 명령 구조를 확인할 수 없다. 같은 기능과 배포본의 질의 생성 방식이나 해당 처리 기록을 대조해야 한다.

## 근거와 출처

- [CWE-89 / CWE-89 / 5.1](../../../../sources/CWE-89.md)
