---
id: RSC-MON-TRIAGE
level: L4
type: 제품 관제 절차
topic: RSC
origin: proposed
waf_vendor: MONITORAPP
task: triage
basis:
- RSC-MON-CHECK
- RSC-MON-SCOPE
- RSC-MON-LOG
source_ids: []
status: draft
version: 0.9.0
updated: '2026-12-22'
---

# 모니터랩 보고서 번호가 붙은 경보의 판본 확인과 인계

**보고서 번호와 장비가 남긴 값을 따로 적는다.** 실습의 `report_pattern=736`은 참고한 행이다. `read_event`에 장비 규칙이 없으면 “보고서에서 전용 항목을 확인했습니다. 장비의 일치 패턴은 미확인입니다”라고 시작한다.

## 1. 번호의 출처와 조사할 판본 확인

요청 시각과 시간대, 서비스, 메서드, 경로, 식별값과 최종 조치를 읽는다. 사전 조회 결과가 있으면 재사용한다. 직접 찾을 때는 `explore_catalog`에 MONITORAPP과 공개 CVE를 넣고 `RSC-10`에서 `trace_basis`로 좁힌다. `read_knowledge`로 번호별 문서를, `read_source`로 `MON-EN` 4절의 요약을 읽는다. 보고서 번호를 `lookup_rule`의 장비 식별자로 넘기지 않는다. 공개 조회에는 요청 내용도 보내지 않는다.

설치 형태, 제품 버전, 당시 정책과 패턴 판본을 확인한다. 해당하는 판본의 설명만 사용한다. 가상 장비 v5 안내서에서는 탐지 로그의 조치 열을, v6 AWS 사양에서는 패턴의 CVE 조회 가능 여부를 확인할 수 있다. `lookup_rule_registry`가 주어져도 정책 버전과 규칙의 관계를 확인하는 데까지만 쓴다. 일치 여부와 차단 사유는 같은 요청의 상세가 필요하다. (`RSC-MON-LOG`)

## 2. 패턴과 독립적으로 요청 조사

제공된 사건 도구로 `read_request_evidence`의 보관 범위와 `read_collection_history`의 변환 이력을 확인한다. 원문이 없으면 738 표기만으로 문자열을 복원하지 않는다. `read_asset_context`에서 당시 패키지와 기능 명세를 확인하고 `read_correlated_events`에서 같은 요청의 같은 입력이 일반 검색과 어떻게 달랐는지 본다.

식별값이 다르면 관측을 빼고, 형식 오류뿐이면 보류한다. 패턴이 범용이어도 격리 분석의 별도 작업 요청이 확인되면 그 근거를 남긴다. 운영 실행은 별도 기록이 필요하다. (`RSC-MON-CHECK`)

## 3. 교대 보고 예시

> 도움말 요청이 차단됐습니다. 736은 분석자가 참고한 보고서 번호입니다. 같은 요청의 격리 기록에서 검색어를 만드는 중 별도 작업이 요구돼 공격 시도를 뒷받침합니다. 운영 서버 실행은 확인되지 않았습니다. 장비 담당자는 당시 판본의 패턴 대장과 이 요청의 패턴별 조치를 확인해 주세요.

이 합성 예시에서 실제로 확보한 필드만 남긴다. 판본이 확인되지 않으면 메뉴를 추정하거나 같은 조회를 반복하지 않는다.

## 근거와 출처

- [RSC-MON-CHECK / 모니터랩 패턴 736과 2248의 증거 범위와 차단 사유 판정](../../L3/RSC-MON-CHECK.md)
- [RSC-MON-SCOPE / 모니터랩 보고서 번호를 현장 패턴과 대조할 범위](../../L1/facts/RSC-MON-SCOPE.md)
- [RSC-MON-LOG / AIWAF-VE의 Action 열과 AIWAAP-VE의 패턴별 CVE 조회](../../L1/facts/RSC-MON-LOG.md)
