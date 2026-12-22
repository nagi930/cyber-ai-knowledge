---
id: demo-log4j-001
type: 합성 비교 사례
topic: LOG4J
group_id: demo-log4j-001
synthetic: true
fixed:
  request: "GET /library/search?title=Log4j HTTP/1.1\r\nHost: docs.example\r\n\r\n"
  context: 공개 기술 서적 제목 검색
vary: 배포된 로깅 구성요소
variants:
- log4j-api만 사용
- log4j-core 포함, 버전 미확인
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# Log4j와 JNDI 관련 탐지 / 배포된 로깅 구성요소

배포된 로깅 구성요소만 변경한다. 두 변형은 같은 사건 그룹에 속한다. 실제 고객에게서 수집한 기록은 포함하지 않는다.
