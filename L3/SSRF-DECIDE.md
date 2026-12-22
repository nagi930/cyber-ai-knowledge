---
id: SSRF-DECIDE
level: L3
type: 판단 기준
topic: SSRF
origin: proposed
basis:
- SSRF-MECH
- SSRF-EXCHANGE
- AWS-SSRF-BODY
- AWS-SSRF-COOKIE
- AWS-SSRF-URIPATH
- AWS-SSRF-QUERYARGUMENTS
- CF-SENTRY-LEGACY
source_ids: []
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# 서버 측 요청 위조 / 요청을 구분하는 근거

입력값이 서버의 실제 요청 대상을 정하는 필드인지 확인한다. 정상 이미지 수집이나 승인된 연동의 근거와, 허용된 목적지 범위를 벗어나려는 동작을 대조한다. 서버가 접속했다는 주장은 별도 관측 자료가 필요하다.

## 근거와 출처

- [SSRF-MECH / 서버 측 요청 위조 / 처리 경계](../L2/SSRF-MECH.md)
- [SSRF-EXCHANGE / Exchange 대응 규칙의 식별 한계](../L1/facts/SSRF-EXCHANGE.md)
- [AWS-SSRF-BODY / AWS WAF / EC2MetaDataSSRF_BODY](../L1/rules/aws/AWS-SSRF-BODY.md)
- [AWS-SSRF-COOKIE / AWS WAF / EC2MetaDataSSRF_COOKIE](../L1/rules/aws/AWS-SSRF-COOKIE.md)
- [AWS-SSRF-URIPATH / AWS WAF / EC2MetaDataSSRF_URIPATH](../L1/rules/aws/AWS-SSRF-URIPATH.md)
- [AWS-SSRF-QUERYARGUMENTS / AWS WAF / EC2MetaDataSSRF_QUERYARGUMENTS](../L1/rules/aws/AWS-SSRF-QUERYARGUMENTS.md)
- [CF-SENTRY-LEGACY / Cloudflare / 100705](../L1/rules/cloudflare/CF-SENTRY-LEGACY.md)
