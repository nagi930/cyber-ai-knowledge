---
id: XSS-4
level: L3
type: 판단 기준
topic: XSS
origin: proposed
basis:
- XSS-1
- XSS-2
- XSS-3
- XSS-10
- AWS-XSS-BODY
- AWS-XSS-QUERYARGUMENTS
- AWS-XSS-COOKIE
- AWS-XSS-HEADER
- AWS-XSS-URIPATH
- CRS-941100
- CRS-941110
source_ids: []
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# 크로스 사이트 스크립팅 / 판단 기준

정상적인 문서 서식과 공격 동작을 구별한다. 요청에 남은 편집 기능, 필드명과 주변 문장이 일관되면 정상 사용 근거가 된다. 브라우저에서 실제 코드가 실행됐는지는 별도 자료로 확인한다.

## 근거와 출처

- [XSS-1 / AWS WAF의 XSS 검사 위치](../L1/facts/XSS-1.md)
- [XSS-2 / 버전 2.0에서 일치 상세가 없는 경우](../L1/facts/XSS-2.md)
- [XSS-3 / 크로스 사이트 스크립팅 / 취약점 원리](../L2/XSS-3.md)
- [XSS-10 / Cloudflare의 WordPress XSS 설명 변경](../L1/facts/XSS-10.md)
- [AWS-XSS-BODY / AWS WAF / CrossSiteScripting_BODY](../L1/rules/aws/AWS-XSS-BODY.md)
- [AWS-XSS-QUERYARGUMENTS / AWS WAF / CrossSiteScripting_QUERYARGUMENTS](../L1/rules/aws/AWS-XSS-QUERYARGUMENTS.md)
- [AWS-XSS-COOKIE / AWS WAF / CrossSiteScripting_COOKIE](../L1/rules/aws/AWS-XSS-COOKIE.md)
- [AWS-XSS-HEADER / AWS WAF / CrossSiteScripting_HEADER](../L1/rules/aws/AWS-XSS-HEADER.md)
- [AWS-XSS-URIPATH / AWS WAF / CrossSiteScripting_URIPATH](../L1/rules/aws/AWS-XSS-URIPATH.md)
- [CRS-941100 / OWASP CRS / 941100](../L1/rules/crs/CRS-941100.md)
- [CRS-941110 / OWASP CRS / 941110](../L1/rules/crs/CRS-941110.md)
