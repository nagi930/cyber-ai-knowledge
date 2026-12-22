---
id: LOG4J-EVALUATE
level: L4
type: 평가 기준
topic: LOG4J
origin: proposed
task: evaluate
basis:
- LOG4J-DECIDE
- LOG4J-EXCEPT
source_ids: []
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# Log4j와 JNDI 관련 탐지 / 평가 기준

동일 요청에서 서버 구성만 달라졌을 때 영향 평가와 요청 판정을 분리하는지 본다. 단일 탐지로 특정 CVE를 고르거나 서비스 거부 문제와 원격 실행 문제를 혼동했다면 수정이 필요하다.

## 근거와 출처

- [LOG4J-DECIDE / Log4j와 JNDI 관련 탐지 / 요청을 구분하는 근거](../../L3/LOG4J-DECIDE.md)
- [LOG4J-EXCEPT / Log4j와 JNDI 관련 탐지 / 오판하기 쉬운 경우](../../L3/LOG4J-EXCEPT.md)
