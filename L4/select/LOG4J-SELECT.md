---
id: LOG4J-SELECT
level: L4
type: 학습 사례 선정
topic: LOG4J
origin: proposed
task: select
basis:
- LOG4J-DECIDE
- LOG4J-EXCEPT
source_ids: []
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# Log4j와 JNDI 관련 탐지 / 학습 사례 선정

동일한 합성 요청에 서로 다른 구성요소 명세를 붙여 적용 범위를 구분하는 과제를 만든다. 서버 명세를 요청 판정의 정답으로 사용하지 않는다. 확인되지 않은 실행 결과는 목표에서 제외한다.

## 근거와 출처

- [LOG4J-DECIDE / Log4j와 JNDI 관련 탐지 / 요청을 구분하는 근거](../../L3/LOG4J-DECIDE.md)
- [LOG4J-EXCEPT / Log4j와 JNDI 관련 탐지 / 오판하기 쉬운 경우](../../L3/LOG4J-EXCEPT.md)
