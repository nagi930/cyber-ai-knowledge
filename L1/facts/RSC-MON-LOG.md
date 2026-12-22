---
id: RSC-MON-LOG
level: L1
type: 수집 범위
topic: RSC
origin: public_summary
waf_vendor: MONITORAPP
basis: []
source_ids:
- MON-VE5
- MON-VE6
status: draft
version: 0.9.0
updated: '2026-12-22'
---

# AIWAF-VE의 Action 열과 AIWAAP-VE의 패턴별 CVE 조회

**로그에서 조치를 읽는 일과 정책에서 패턴의 용도를 찾는 일은 다르다.** 모니터랩의 두 공개 자료는 각기 다른 가상 장비 판본을 설명한다. 현장 제품을 식별한 뒤 맞는 자료만 적용한다.

| 확인한 판본 | 자료를 찾을 위치 | 답을 얻을 수 있는 질문 |
| --- | --- | --- |
| AIWAF-VE v5.0.2 | 빠른 시작 안내서 23쪽의 Web UI → Log analysis → Detection log view | 해당 로그 행의 `Action` 열에서 탐지와 차단 결과를 구분한다. 안내서의 예시는 다른 공격 유형이다. (`MON-VE5`) |
| AIWAAP-VE v6.0.0 AWS | 사양서의 개별 탐지 패턴 CVE 조회와 정책별 내장 패턴 설정 항목 | 패턴이 어떤 취약점에 연결되는지 조사할 수 있다. 그 정책에서 패턴을 켜거나 끌 수 있다. (`MON-VE6`) |

## 자료를 한 화면처럼 읽으면 생기는 오류

실습에는 `AIWAF / AIWAAP`이라는 제품군과 합성 결과 `BLOCK`만 있다. 이 값으로 v5의 `Action` 화면을 보았다고 말할 수 없다. v6 사양의 CVE 조회 기능도 실제 조회 결과를 제공하지 않는다.

v6 사양에는 탐지 근거 강조 표시와 민감정보를 가리는 기능이 함께 나온다. 표시된 글자가 일부뿐이면 어느 구간이 가려졌는지 확인한다. 제공되지 않은 원문을 채워 넣지 않는다. (`MON-VE6`)

## 근거와 출처

- [MON-VE5 / AIWAF-VE v5.0.2 탐지 로그의 Action 열](../../sources/MON-VE5.md)
- [MON-VE6 / AIWAAP-VE v6.0.0 AWS 사양의 패턴별 CVE 조회](../../sources/MON-VE6.md)
