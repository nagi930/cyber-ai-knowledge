---
id: RSC-F5-TRIAGE
level: L4
type: 제품 관제 절차
topic: RSC
origin: proposed
waf_vendor: F5
task: triage
basis:
- RSC-F5-CHECK
- RSC-F5-LOG
- RSC-F5-POLICY
source_ids: []
status: draft
version: 0.10.0
updated: '2026-12-22'
---

# F5 BIG-IP React2Shell 경보의 시그니처 확인과 관제 절차

공개 시그니처의 탐지 목적과 같은 요청의 위반별 조치를 따로 확인한다. **최종 조치만 남은 경보에서는 차단을 지시한 규칙을 쓰기 전에 당시 판본과 위반의 관계를 찾는다.** (`RSC-F5-CHECK`)

## 1. 공개 규칙 경로 선택

`read_event`가 제공되면 장비 제품군과 전체 규칙 번호를 요청 식별 정보, 조치, 분석자가 지정한 CVE와 분리한다. worker가 준비한 경로와 출처가 이 단서에 맞으면 재사용한다.

직접 찾을 때는 BIG-IP ASM 또는 Advanced WAF로 확인된 경우에만 `BIG-IP ASM/Advanced WAF` 그룹을 사용한다. `lookup_rule`에서 일치한 `rule.fact`를 `RSC-10`의 `trace_basis`에 `rule_id`로 전달한다. `read_knowledge`와 `read_source`에서 해당 번호의 의미와 공지 범위를 확인한다. 제품군이 빠지거나 다르면 후보와 불일치를 구분한다. 별도의 CVE 단서가 있으면 F5 제품 범위를 유지해 주제를 조사한다.

## 2. 요청별 조치와 정책 대조

1. 원본이 제공됐다면 Support ID, 장비, 시각, 경로와 정책을 맞춘 뒤 `sig_ids`와 `staged_sig_ids`를 구분한다. 두 목록을 합친 요약만 있으면 원래 목록을 추정하지 않는다. (`RSC-F5-LOG`)
2. 당시 정책의 동작 모드, 해당 위반의 차단 설정과 시그니처 사용 상태를 확인한다. 갱신본이 시험 중이라면 이전 판본을 유지했는지 대조한다. 현재 화면만으로 과거를 채우지 않는다. (`RSC-F5-POLICY`)
3. `lookup_rule_registry`는 규칙과 정책 버전의 연결을 대조하는 데 쓴다. 이 도구의 결과에는 위반별 조치가 없다. 요청별 상세가 없으면 원인 귀속만 유보하고 적용 가능한 반례를 남긴다.

## 3. 요청 분석과 인계

`RSC-10`으로 돌아가 보관된 의심 구간과 당시 서비스 명세, 처리 기록을 대조한다. 차단된 요청의 `response_code`를 운영 실행 증거로 사용하지 않는다. 사건 도구가 제공되지 않았다면 입력에 남은 기록만 사용한다.

결과에는 확인한 번호의 출처, 사건 당시 적용 가능성, 실제 조치와 연결된 위반, 요청 판정과 운영 영향을 근거별로 나눠 적는다. 원래 위반 목록이 필요하면 로그 담당자에게 요청 상세를, 판본이 모호하면 정책 담당자에게 설치 및 시험 적용 이력을 요청하도록 인계한다. 새 자료가 생기면 해당 판단만 재검토한다.

## 근거와 출처

- [RSC-F5-CHECK / F5 BIG-IP 시그니처의 차단 관여 여부 판정 기준](../../L3/RSC-F5-CHECK.md)
- [RSC-F5-LOG / F5 BIG-IP ASM 위반 로그의 요청 조치와 시그니처 필드](../../L1/facts/RSC-F5-LOG.md)
- [RSC-F5-POLICY / F5 BIG-IP의 차단 모드, 위반별 조치와 시그니처 시험 적용](../../L1/facts/RSC-F5-POLICY.md)
