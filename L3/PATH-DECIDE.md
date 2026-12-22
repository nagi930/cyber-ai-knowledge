---
id: PATH-DECIDE
level: L3
type: 판단 기준
topic: PATH
origin: proposed
basis:
- PATH-MECH
- AWS-PATH-QUERYARGUMENTS
- AWS-PATH-URIPATH
- AWS-PATH-BODY
- CF-PATH-1
- CF-PATH-2
- CRS-930100
- CRS-930110
- PATH-CF
source_ids: []
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# 경로 탐색 / 요청을 구분하는 근거

일치한 값이 실제 파일의 기준 디렉터리와 어떤 관계인지 확인한다. 기능이 허용한 범위를 이탈하려는 경로 선택 동작과 일반적인 상대 경로 참조를 비교한다. 서버가 읽은 파일의 내용은 별도 증거다.

## 근거와 출처

- [PATH-MECH / 경로 탐색 / 처리 경계](../L2/PATH-MECH.md)
- [AWS-PATH-QUERYARGUMENTS / AWS WAF / GenericLFI_QUERYARGUMENTS](../L1/rules/aws/AWS-PATH-QUERYARGUMENTS.md)
- [AWS-PATH-URIPATH / AWS WAF / GenericLFI_URIPATH](../L1/rules/aws/AWS-PATH-URIPATH.md)
- [AWS-PATH-BODY / AWS WAF / GenericLFI_BODY](../L1/rules/aws/AWS-PATH-BODY.md)
- [CF-PATH-1 / Cloudflare / 1c3d3022129c48e9bb52e953fe8ceb2f](../L1/rules/cloudflare/CF-PATH-1.md)
- [CF-PATH-2 / Cloudflare / ca955959c4ab4b1f84f681a4d0a5c982](../L1/rules/cloudflare/CF-PATH-2.md)
- [CRS-930100 / OWASP CRS / 930100](../L1/rules/crs/CRS-930100.md)
- [CRS-930110 / OWASP CRS / 930110](../L1/rules/crs/CRS-930110.md)
- [PATH-CF / Cloudflare의 Apache 경로 탐색 공지](../L1/facts/PATH-CF.md)
