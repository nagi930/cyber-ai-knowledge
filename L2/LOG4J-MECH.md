---
id: LOG4J-MECH
level: L2
type: 취약점 원리
topic: LOG4J
origin: public_summary
attack: Log4j와 JNDI 관련 탐지
aliases:
- Log4Shell
- JNDI
- Log4j
- 로그 처리
- Log4j Core
basis:
- LOG4J-FACT
- CVE-2021-44228
- CVE-2021-45046
- CVE-2021-45105
source_ids:
- LOG4J
status: draft
version: 0.4.0
updated: '2026-12-22'
---

# Log4j와 JNDI 관련 탐지 / 처리 경계

애플리케이션은 전달받은 값과 실행 문맥을 구성된 형식에 따라 로그에 기록한다. 요청에서 값이 보인다는 사실과 그 값이 실제로 특정 로깅 구현체까지 전달돼 해석됐다는 주장은 따로 검증한다. `LOG4J-FACT`와 Apache의 `LOG4J` 공지에서 구성 요소와 개별 CVE의 적용 조건을 확인한다.

## 어느 단계가 달라지는가

- CVE-2021-44228을 검토할 때는 실제로 사용한 구현체가 Log4j Core인지 구분한다. API만으로는 이 공지의 구현 조건을 충족하지 않는다.
- CVE-2021-45046에서는 최초 수정판이라는 표지만으로 결론을 내리지 않는다. 비기본 레이아웃에서 스레드 문맥이 어떤 값으로 들어가는지가 별도 조건이다.
- CVE-2021-45105에서는 조회가 재귀적으로 평가되는 조건과 서비스 가용성 영향을 살핀다. 다른 CVE의 실행 결과를 그대로 적용할 수 없다.

## 관측이 끝나는 지점

요청 기록은 입력을, 배포 내역과 로그 설정은 처리 가능성을 보여 준다. 이 사건의 처리와 영향을 주장하려면 해당 작업의 처리 이력 또는 장애 기록이 필요하다. 같은 시각대의 오류만으로 원인을 연결하지 않는다.

## 근거와 출처

- [LOG4J-FACT / 로깅 라이브러리와 실행 환경](../L1/facts/LOG4J-FACT.md)
- [CVE-2021-44228 / Apache Log4j Core / CVE-2021-44228](../L1/cve/CVE-2021-44228.md)
- [CVE-2021-45046 / Apache Log4j Core / CVE-2021-45046](../L1/cve/CVE-2021-45046.md)
- [CVE-2021-45105 / Apache Log4j Core / CVE-2021-45105](../L1/cve/CVE-2021-45105.md)
- [LOG4J / Logging Services 보안 공지](../sources/LOG4J.md)
