---
id: RSC-3
level: L1
type: knowledge
domain: cybersecurity
tags: [수집 범위]
topic: RSC
origin: public_summary
waf_vendor: Cloudflare
basis: []
source_ids:
- CF-LOG
- CF-MATCH
status: draft
version: 0.11.0
updated: '2026-12-22'
---

# Cloudflare 일치 문자열의 보관 범위

## 일치 기록의 생성 조건

확인한 문서에서 Payload Logging은 Enterprise 요금제 기능이다(`CF-LOG` 도입부). 같은 문서의 `Supported rules`에 따르면 관리형 규칙과 사용자 지정 규칙을 지원한다. 요청 빈도 제한 규칙은 해당하지 않는다. 기능을 켜기 전의 과거 이벤트에는 이 기능으로 일치 자료가 생기지 않는다. 과거 사건에 적용하려면 당시의 지원 범위와 활성화 이력이 필요하다.

## 같은 필드에 여러 규칙이 일치할 때의 보관 범위

여러 규칙이 같은 필드를 검사하면 기록은 그 필드의 마지막 일치에 대응한다(`CF-LOG`, `Supported rules`). 일치 부분이 하나 보여도 분석 중인 규칙에서 나온 값인지 별도 대조가 필요하다.

`CF-MATCH`의 `Structure of encrypted_matched_data property in Logpush`에서 `content`는 일치한 부분이다. `before`와 `after`는 선택 사항이며 양쪽 각각 최대 15바이트다. 이 문맥만으로 전체 요청이나 다른 필드의 부재를 입증할 수 없다.

## 제품 기록과 별도 저장소

제품이 처음 기록한 시점과 관제 저장소에 전송하기 시작한 시점은 서로 다른 사실이다. 이미 생성된 과거 기록을 별도 저장소가 나중에 가져왔는지는 위 자료로 확인할 수 없다. 저장소별 적재 이력과 필드 범위가 필요하다.

## 근거와 출처

- [CF-LOG / Payload logging / Supported rules](../../../../sources/CF-LOG.md)
- [CF-MATCH / Logpush / 일치 내용 구조](../../../../sources/CF-MATCH.md)
