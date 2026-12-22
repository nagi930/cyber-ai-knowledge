---
id: METRIC-RSC-BLOCKED
type: metric
status: draft
version: 0.11.0
updated: '2026-12-22'
domain: cybersecurity
origin: proposed
unit: WAF 처리 건
time_field: waf_request.event_utc
formula: 최종 조치가 BLOCK이고 is_rsc가 1인 일치 기록을 가진 request_key의 고유 개수
uses:
- DATA-WAF-REQUEST
- DATA-WAF-MATCH
references:
- TERM-WAF-BLOCK
---

# React2Shell 규칙이 일치한 차단 요청 수

[차단](../term/waf-요청-차단과-차단-사유.md)된 처리 건 중에서 React2Shell 규칙이 하나라도 일치한 건을 센다. 기준 시각은 UTC이며 시작 시각을 포함하고 끝 시각을 제외한다.

[요청](../dataset/요청별-waf-최종-조치.md)과 [규칙 일치 내역](../dataset/요청과-규칙별-일치-내역.md)을 처리 키로 연결한다. 한 요청에 두 규칙이 일치해도 한 번만 센다. 미분류 규칙만 있는 요청과 최종 조치가 미확인인 요청은 확인된 수치에서 제외하고 누락 범위를 알린다.

차단 사유에 React2Shell 규칙이 명시된 경우를 먼저 센다. 차단 사유 목록이 완전하고 모든 관련 값이 확인된 경우에만 다른 규칙 단독 사유로 분류한다. 나머지는 원인 미확인으로 남긴다. 세 범주의 합이 전체와 일치해야 한다. 이 수치로 공격 성공이나 방어율을 계산할 수 없다.

[SQLite 구현](../query/react2shell-차단-요청과-사유별-집계.md)
