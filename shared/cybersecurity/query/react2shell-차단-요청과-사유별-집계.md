---
id: QUERY-RSC-BLOCKED
type: query
status: draft
version: 0.11.0
updated: '2026-12-22'
domain: cybersecurity
origin: proposed
engine: SQLite
parameters:
- start_utc
- end_utc
outputs:
- blocked_with_rsc_match
- rsc_cited
- other_only
- cause_unknown
implements:
- METRIC-RSC-BLOCKED
uses:
- DATA-WAF-REQUEST
- DATA-WAF-MATCH
---

# React2Shell 규칙이 일치한 차단 요청 수와 사유별 내역을 구하는 SQL

[차단 요청 수](../metric/react2shell-규칙이-일치한-차단-요청-수.md)를 [요청](../dataset/요청별-waf-최종-조치.md)과 [일치 내역](../dataset/요청과-규칙별-일치-내역.md)에서 계산한다. 두 시각을 요청 마트와 같은 UTC 형식으로 바인딩한다. 시작 시각은 끝 시각보다 빨라야 한다.

처리 키의 유일성과 두 표의 수집 범위를 먼저 점검한다. 요청별로 묶어 중복을 제거하고 전체, RSC 사유 포함, 다른 사유만 확인, 원인 미확인 순서로 반환한다. 자료 수집이 불완전하면 결과가 0이어도 실제 차단이 없었다고 보고하지 않는다.

```sql
WITH blocked AS (
    SELECT r.request_key,
           MAX(CASE WHEN m.is_rsc = 1 AND m.is_cause = 1
                    THEN 1 ELSE 0 END) AS rsc_cited,
           MAX(CASE WHEN m.is_rsc = 0 AND m.is_cause = 1
                    THEN 1 ELSE 0 END) AS other_cited,
           MAX(CASE WHEN m.is_cause IS NULL
                          OR (m.is_cause = 1 AND m.is_rsc IS NULL)
                    THEN 1 ELSE 0 END) AS unresolved,
           r.causes_complete
    FROM waf_request AS r
    JOIN rule_match AS m ON m.request_key = r.request_key
    WHERE r.event_utc >= :start_utc AND r.event_utc < :end_utc
      AND r.final_action = 'BLOCK'
    GROUP BY r.request_key, r.causes_complete
    HAVING MAX(m.is_rsc) = 1
), classified AS (
    SELECT request_key,
           CASE WHEN rsc_cited = 1 THEN 'rsc'
                WHEN causes_complete = 1 AND other_cited = 1
                     AND unresolved = 0 THEN 'other'
                ELSE 'unknown' END AS cause
    FROM blocked
)
SELECT COUNT(*) AS blocked_with_rsc_match,
       COUNT(CASE WHEN cause = 'rsc' THEN 1 END) AS rsc_cited,
       COUNT(CASE WHEN cause = 'other' THEN 1 END) AS other_only,
       COUNT(CASE WHEN cause = 'unknown' THEN 1 END) AS cause_unknown
FROM classified
```

이 조회문은 합성 데이터용이다. 지식 도구는 SQL을 실행하지 않는다.
