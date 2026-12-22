---
id: LOG4J-DECIDE
level: L3
type: 판단 기준
topic: LOG4J
origin: proposed
basis:
- LOG4J-MECH
- AWS-LOG4J-HEADER
- AWS-LOG4J-QUERYSTRING
- AWS-LOG4J-BODY
- AWS-LOG4J-URIPATH
- CF-LOG4J-HEADER
- CF-LOG4J-BODY
- CF-LOG4J-URL
- F5-200104768
- F5-200104769
- F5-200004450
- F5-200004451
- F5-200004474
- F5-200104770
- F5-200104771
- F5-200104772
- F5-200104773
- CRS-944150
- CRS-944151
- CRS-944152
source_ids: []
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# Log4j와 JNDI 관련 탐지 / 요청을 구분하는 근거

일치 위치와 값의 기능을 먼저 확인한다. 기술 문서나 교육용 검색과 의심스러운 처리 유도 동작을 비교한다. 판정은 요청을 기준으로 하고 구성요소와 버전 정보는 환경의 영향 범위에 사용한다.

## 근거와 출처

- [LOG4J-MECH / Log4j와 JNDI 관련 탐지 / 처리 경계](../L2/LOG4J-MECH.md)
- [AWS-LOG4J-HEADER / AWS WAF / Log4JRCE_HEADER](../L1/rules/aws/AWS-LOG4J-HEADER.md)
- [AWS-LOG4J-QUERYSTRING / AWS WAF / Log4JRCE_QUERYSTRING](../L1/rules/aws/AWS-LOG4J-QUERYSTRING.md)
- [AWS-LOG4J-BODY / AWS WAF / Log4JRCE_BODY](../L1/rules/aws/AWS-LOG4J-BODY.md)
- [AWS-LOG4J-URIPATH / AWS WAF / Log4JRCE_URIPATH](../L1/rules/aws/AWS-LOG4J-URIPATH.md)
- [CF-LOG4J-HEADER / Cloudflare / 6b1cc72dff9746469d4695a474430f12](../L1/rules/cloudflare/CF-LOG4J-HEADER.md)
- [CF-LOG4J-BODY / Cloudflare / 0c054d4e4dd5455c9ff8f01efe5abb10](../L1/rules/cloudflare/CF-LOG4J-BODY.md)
- [CF-LOG4J-URL / Cloudflare / 5f6744fa026a4638bda5b3d7d5e015dd](../L1/rules/cloudflare/CF-LOG4J-URL.md)
- [F5-200104768 / F5 / 200104768](../L1/rules/f5/F5-200104768.md)
- [F5-200104769 / F5 / 200104769](../L1/rules/f5/F5-200104769.md)
- [F5-200004450 / F5 / 200004450](../L1/rules/f5/F5-200004450.md)
- [F5-200004451 / F5 / 200004451](../L1/rules/f5/F5-200004451.md)
- [F5-200004474 / F5 / 200004474](../L1/rules/f5/F5-200004474.md)
- [F5-200104770 / F5 / 200104770](../L1/rules/f5/F5-200104770.md)
- [F5-200104771 / F5 / 200104771](../L1/rules/f5/F5-200104771.md)
- [F5-200104772 / F5 / 200104772](../L1/rules/f5/F5-200104772.md)
- [F5-200104773 / F5 / 200104773](../L1/rules/f5/F5-200104773.md)
- [CRS-944150 / OWASP CRS / 944150](../L1/rules/crs/CRS-944150.md)
- [CRS-944151 / OWASP CRS / 944151](../L1/rules/crs/CRS-944151.md)
- [CRS-944152 / OWASP CRS / 944152](../L1/rules/crs/CRS-944152.md)
