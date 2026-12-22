---
id: DATA-WAF-REQUEST
type: dataset
status: draft
version: 0.11.0
updated: '2026-12-22'
domain: cybersecurity
origin: proposed
table: waf_request
grain: WAF 처리 건당 한 행
keys:
- request_key
columns:
- request_key
- event_utc
- final_action
- causes_complete
references:
- TERM-WAF-BLOCK
---

# 요청별 WAF 최종 조치

방화벽이 한 요청을 처리한 결과를 한 행에 기록하는 합성 마트 명세다. 여러 장비에 걸친 사용자 요청 수를 세려면 장비 사이의 연결 근거가 별도로 필요하다.

| 열 | 의미와 제약 |
| --- | --- |
| `request_key` | 전체 분석 범위에서 유일한 처리 키다. 출처 시스템의 ID가 중복될 수 있으면 장비와 서비스 범위를 먼저 구분한다. |
| `event_utc` | 처리 시각을 UTC로 통일한 문자열이다. 초 단위의 `YYYY-MM-DDTHH:MM:SSZ` 형식을 사용한다. |
| `final_action` | 요청별 최종 조치다. `BLOCK`은 차단, `ALLOW`는 허용이며 미확인 값은 NULL이다. |
| `causes_complete` | 차단 사유 전체를 대조할 수 있을 때만 1이다. 불완전하면 0, 확인하지 못하면 NULL이다. |

원천은 공개 실습용 합성 입력이다. 보고 전에 기간 누락, 시간대, 키 중복, 조치 미확인을 확인한다. 운영 보존 기간이나 갱신 주기는 가정하지 않는다.

[요청 차단의 정의](../term/waf-요청-차단과-차단-사유.md)
