---
id: SSRF-DECIDE
level: L3
type: knowledge
domain: cybersecurity
tags: [판단 기준]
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
version: 0.11.0
updated: '2026-12-22'
---

# SSRF 경보에서 URL의 용도와 목적지 제한을 판단하는 기준

`SSRF-MECH`에서 첫 요청의 값과 서버 작업의 목적지를 구별한다. 의심된 필드가 서버의 작업 대상을 정하는지, 그 작업에 어떤 제한이 적용되는지가 판단의 기준이다. 탐지명이나 URL의 존재만으로는 두 질문에 답할 수 없다.

## 입력 필드의 용도와 목적지 제한 대조

1. 경보가 지목한 위치와 확인한 입력이 같은지 대조한다. 문제가 된 부분이 일반 인용문인지, 자원을 가져오는 주체에게 전달되는 값인지 해당 배포의 기능 명세로 구분한다. 저장 뒤 미리보기처럼 후속 작업도 범위에 넣는다.
2. 제출 행위에 적용되는 제한과 실제 송신에 적용되는 제한을 구분한다. 정책의 대상, 적용 시점, 승인 범위와 예외를 확인한다. 목적지 허용 여부만으로 글을 적는 행위까지 같은 제한을 적용하지 않는다.
3. 같은 값으로 가능한 정상 기능과 위반 동작을 나란히 놓는다. 어떤 입력이나 처리 단계가 다른 설명을 배제하는지 지목한다.

| 판정 | 근거 조합 | 결론이 달라질 수 있는 자료 |
| --- | --- | --- |
| 오탐 후보 | 해당 요청이 승인된 문서 인용으로만 처리되거나, 목적지 사용이 허용된 정상 기능이며 관련 문맥에 반대 근거가 없다. | 외부 자원을 읽는 추가 경로나 당시 예외의 만료가 확인되면 해당 설명을 재검토한다. |
| 정탐 후보 | 실제로 목적지를 지정하는 필드에 적용 정책이 금지한 대상이 제출됐고 예외도 없다. 이 경우 근거는 제출 제한 위반이다. | 적용 정책이 송신만 제한한다면 제출만으로 위반을 확정할 수 없다. |
| 보류 | 필드 역할이나 적용 제한을 알 수 없어 정상 사용과 위반이 모두 가능하다. | 충돌한 명세 중 당시 배포본이 확인되면 그 명세로 다시 검토한다. |

서버의 실제 통신, 응답 내용과 전달 여부는 각각 구분한다. 요청 자체에 독립적인 공격 근거가 있으면 별도로 설명하고, 정책 위반에서 공격 의도를 추정하지 않는다.

## 근거와 출처

- [SSRF-MECH / 사용자가 입력한 URL이 서버의 요청 목적지가 되는 과정](../../../L2/cybersecurity/ssrf/입력한-url과-서버의-요청-목적지.md)
- [SSRF-EXCHANGE / Cloudflare의 Exchange 대응 규칙과 개별 CVE의 연결 한계](../../../L1/cybersecurity/ssrf/facts/cloudflare-exchange-규칙별-cve-식별-한계.md)
- [AWS-SSRF-BODY / AWS WAF / EC2MetaDataSSRF_BODY](../../../INDEX.md#제품별-규칙)
- [AWS-SSRF-COOKIE / AWS WAF / EC2MetaDataSSRF_COOKIE](../../../INDEX.md#제품별-규칙)
- [AWS-SSRF-URIPATH / AWS WAF / EC2MetaDataSSRF_URIPATH](../../../INDEX.md#제품별-규칙)
- [AWS-SSRF-QUERYARGUMENTS / AWS WAF / EC2MetaDataSSRF_QUERYARGUMENTS](../../../INDEX.md#제품별-규칙)
- [CF-SENTRY-LEGACY / Cloudflare / 100705](../../../INDEX.md#제품별-규칙)
