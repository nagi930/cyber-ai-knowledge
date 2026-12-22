---
id: LOG4J-EXCEPT
level: L3
type: knowledge
domain: cybersecurity
tags: [반례]
topic: LOG4J
origin: proposed
basis:
- LOG4J-DECIDE
source_ids: []
status: draft
version: 0.11.0
updated: '2026-12-22'
---

# 범용 JNDI 탐지나 Log4j 버전만으로 요청을 오판하는 경우

범용 JNDI 시그니처는 특정 Log4j CVE의 확인을 뜻하지 않는다. 서버에 해당 구현체가 없어도 공격 시도는 가능하다. 반대로 영향 버전이 설치됐다는 사실만으로 정상적인 문서 검색이 공격이 되지는 않는다.

## 근거와 출처

- [LOG4J-DECIDE / Log4j 탐지에서 문서 검색과 로그 처리 유도 시도를 구분하는 기준](문서-검색과-로그-처리-유도-시도-구분.md)
