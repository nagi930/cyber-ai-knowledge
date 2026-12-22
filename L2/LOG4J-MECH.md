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
- F5-JNDI
- AWS-BASE
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# Log4j와 JNDI 관련 탐지 / 처리 경계

애플리케이션이 외부 입력을 로그에 기록할 때 실제로 쓰는 로깅 구현체와 설정에 따라 값이 해석되는 방식이 달라진다. 네트워크에서 관찰된 값과 로깅 시스템의 처리 결과는 서로 다른 관측이다.

## 근거와 출처

- [LOG4J-FACT / 로깅 라이브러리와 실행 환경](../L1/facts/LOG4J-FACT.md)
- [CVE-2021-44228 / Apache Log4j Core / CVE-2021-44228](../L1/cve/CVE-2021-44228.md)
- [CVE-2021-45046 / Apache Log4j Core / CVE-2021-45046](../L1/cve/CVE-2021-45046.md)
- [CVE-2021-45105 / Apache Log4j Core / CVE-2021-45105](../L1/cve/CVE-2021-45105.md)
- [LOG4J / Logging Services 보안 공지](../sources/LOG4J.md)
- [F5-JNDI / K59329043 / BIG-IP ASM 및 Advanced WAF](../sources/F5-JNDI.md)
- [AWS-BASE / Baseline rule groups / Known bad inputs, Core rule set](../sources/AWS-BASE.md)
