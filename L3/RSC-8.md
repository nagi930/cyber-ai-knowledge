---
id: RSC-8
level: L3
type: 판단 기준
topic: RSC
origin: proposed
basis:
- RSC-1
- RSC-2
- RSC-3
- RSC-5
- RSC-7
- RSC-4
- AWS-RSC-BODY
source_ids: []
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# React2Shell / 판단 기준

분리해서 판단할 항목은 규칙이 지목한 취약점, 요청의 공격 시도 여부, 서버에서의 실행 여부다. 전체 규칙 ID가 확인돼도 정상 사용과 공격 시도를 구분할 단서가 없다면 요청 판정을 보류한다. 서버 영향은 별도 증거로 확인한다.

## 근거와 출처

- [RSC-1 / Cloudflare의 React 규칙 변경 이력](../L1/facts/RSC-1.md)
- [RSC-2 / AWS WAF의 React 본문 검사와 상세 기록](../L1/facts/RSC-2.md)
- [RSC-3 / Cloudflare 일치 문자열의 보관 범위](../L1/facts/RSC-3.md)
- [RSC-5 / React 서버 컴포넌트에 대한 최초 영향 공지](../L1/cve/RSC-5.md)
- [RSC-7 / React2Shell / 취약점 원리](../L2/RSC-7.md)
- [RSC-4 / 검사 크기 확대와 같은 날의 후속 정정](../L1/facts/RSC-4.md)
- [AWS-RSC-BODY / AWS WAF / ReactJSRCE_BODY](../L1/rules/aws/AWS-RSC-BODY.md)
