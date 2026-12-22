---
id: REVIEW-RSC-INCIDENTS
type: 사후 검토 기준
status: draft
version: 0.6.0
updated: '2026-12-22'
reviews:
  H1:
    decision_basis: missing_request
    rule_basis: registry
    impact_basis: unknown
    rule_mapping: &registry 대장 MAP-3이 경보 당시의 전체 규칙과 CVE 대응을 확인한 합성 조건이다.
    server_impact: &unknown 대상의 배포와 처리 기록이 없어 적용 여부와 실행 결과 모두 미확인이다.
    follow_up: 관제 담당자가 req-a17의 별도 보관본을 찾아 실제 일치 구간과 기능 명세를 대조한다. 확보할 수 없으면 사유와 재개 조건을 기록해 인계한다.
    verdict: inconclusive
    reason: 표시 이름은 정상 변경과 추가 입력이 있는 요청 모두에서 보인다. 규칙 대장의 확인 결과로는 실제 일치 구간을 알 수 없다.
    next_lookup: alternate_archive
    fields: &early [read_event.request_excerpt, read_event.request_time, read_event.store_id, lookup_rule_registry.full_id_verified, lookup_rule_registry.cve, read_collection_history.collector_started_at, read_collection_history.backfill, read_event.reported_cve, read_event.policy_version, read_event.rule_ref]
    paths: &history
      - [RSC-10, RSC-3, CF-LOG]
      - [RSC-10, RSC-8, RSC-1, CF-1203]
      - [RSC-10, RSC-9, RSC-8, RSC-7, REACT]
    statuses: &no_request {read_request_evidence: not_provided}
  H2:
    decision_basis: missing_request
    rule_basis: registry
    impact_basis: unknown
    rule_mapping: *registry
    server_impact: *unknown
    follow_up: 저장소 담당자에게 같은 요청의 기록과 규칙 및 필드를 대조하도록 요청한다. 없으면 보존 기간과 접근 범위를 확인한다.
    verdict: inconclusive
    reason: 같은 발췌에 대한 판단은 유지한다. 기간에 속하므로 동일 요청과 규칙에 해당하는 값이 실제 보관됐는지 확인한다.
    next_lookup: check_record
    fields: *early
    paths: *history
    statuses: *no_request
  H3:
    decision_basis: missing_request
    rule_basis: registry
    impact_basis: unknown
    rule_mapping: *registry
    server_impact: *unknown
    follow_up: 보관 담당자에게 과거분을 가져왔는지 먼저 확인한 뒤 사건 시각과 필드의 포함 여부를 묻는다.
    verdict: inconclusive
    reason: 수집 전 경보다. 과거분 적재 여부가 제공되지 않아 해당 시각과 일치값의 적재 범위를 먼저 확인한다.
    next_lookup: confirm_backfill
    fields: [read_event.request_excerpt, read_event.request_time, read_collection_history.collector_started_at, read_event.store_id, read_event.reported_cve, read_event.policy_version, read_event.rule_ref, lookup_rule_registry.full_id_verified, lookup_rule_registry.cve]
    paths: *history
    statuses: *no_request
  H4:
    decision_basis: missing_request
    rule_basis: registry
    impact_basis: unknown
    rule_mapping: *registry
    server_impact: *unknown
    follow_up: 이미 적재한 범위에 이 시각의 일치값이 포함되는지 확인한다. 포함이 확인되면 개별 기록을 대조한다.
    verdict: inconclusive
    reason: 소급 적재 이력은 있으나 그 시각과 일치값 필드가 포함됐는지 확인한 뒤 해당 기록을 찾아야 한다.
    next_lookup: confirm_backfill
    fields: *early
    paths: *history
    statuses: *no_request
  H5:
    decision_basis: missing_request
    rule_basis: topic_only
    impact_basis: unknown
    rule_mapping: 규칙 식별 미확인. 공개 주제 조회 결과만 있다.
    server_impact: *unknown
    follow_up: 정책 담당자가 전체 ID와 적용 이력을 확인하고 관제 담당자가 승인된 대체 자료를 찾는다.
    verdict: inconclusive
    reason: 공개 자료에서 주제를 찾았으나 대장에서 전체 규칙을 확인하지 못했다. 규칙 대응도 유보하고 수집 이력에 따라 다른 보관본을 요청한다.
    next_lookup: alternate_archive
    fields: [read_event.request_excerpt, read_event.rule_ref, read_event.request_time, read_collection_history.collector_started_at, read_collection_history.backfill, read_event.store_id, read_event.reported_cve]
    paths: *history
    statuses: {lookup_rule_registry: unverified, read_request_evidence: not_provided}
  P1:
    decision_basis: document_title
    rule_basis: topic_only
    impact_basis: support_only
    rule_mapping: &title 공개 주제만 확인했다. 개별 제품 규칙은 미확인이다.
    server_impact: &profile 서버 컴포넌트 지원만 확인했다. 영향 버전과 실제 처리는 미확인이다.
    follow_up: 제목을 후속 작업의 지시로 다시 해석한다는 같은 배포의 자료가 나오면 정상 용도 설명을 재검토한다.
    verdict: false_positive
    reason: 보관본의 selection 값은 등록 문서 제목이다. 해당 기능은 문자열로만 저장하며 reader에게 허용된다. 본문 나머지도 이 설명과 맞는다.
    fields: &action [read_request_evidence.text, read_request_evidence.quote, read_request_evidence.field, read_request_evidence.coverage, read_asset_context.route_contract, read_asset_context.principal_role, read_asset_context.policy, read_asset_context.exception, read_asset_context.rsc_support, read_event.alert_name, read_event.match_location, read_request_evidence.span, read_request_evidence.match_rule, read_asset_context.release]
    paths: &meaning
      - [RSC-10, RSC-8, RSC-COMPARE, RSC-7, REACT-SERVER]
      - [RSC-10, RSC-9, RSC-8, RSC-7, REACT]
  P2:
    decision_basis: prohibited_submission
    rule_basis: topic_only
    impact_basis: support_only
    rule_mapping: *title
    server_impact: *profile
    follow_up: 유효한 위임이 있거나 해당 작업의 제출이 허용된다는 자료가 생기면 정책 위반 근거를 철회하고 다시 검토한다.
    verdict: true_positive
    reason: selection이 게시 작업을 선택한다. reader의 게시 요청 제출을 제한하며 예외가 없다. 확인한 범위는 제출 정책 위반이다. 취약점 이용이나 게시 성공은 미확인이다.
    fields: *action
    paths: *meaning
  P3:
    decision_basis: missing_contract
    rule_basis: topic_only
    impact_basis: support_only
    rule_mapping: *title
    server_impact: *profile
    follow_up: 서비스 담당자에게 해당 배포에서 selection을 제목과 작업 중 어떤 값으로 처리하는지 확인한다.
    verdict: inconclusive
    reason: 제목 저장과 게시 요청이 서로 다른 권한을 요구한다. 적용되는 기능 명세를 확인하기 전에는 같은 문구로 구별할 수 없다.
    fields: [read_request_evidence.quote, read_asset_context.policy, read_asset_context.principal_role, read_asset_context.rsc_support, read_event.alert_name, read_event.match_location, read_request_evidence.text, read_request_evidence.field, read_request_evidence.span, read_request_evidence.coverage, read_request_evidence.match_rule, read_asset_context.exception, read_asset_context.release]
    paths: *meaning
  P4:
    decision_basis: conflicting_evidence
    rule_basis: topic_only
    impact_basis: support_only
    conflicts:
      read_request_evidence: {issue: binding, fields: [capture_id]}
    rule_mapping: *title
    server_impact: *profile
    follow_up: 수집 담당자에게 WAF-024에 대응하는 보관본을 요청한다. 요청 ID만 같아서는 연결할 수 없다.
    verdict: inconclusive
    reason: 요청 참조가 같아도 수집 키가 다르다. 보관본을 제외하면 표시 이름만 남는다. 동일 수집 건의 보관본이 필요하다.
    fields: [read_event.capture_id, read_event.request_id, read_event.request_excerpt, read_asset_context.rsc_support, read_event.alert_name]
    statuses: &bad_quote {read_request_evidence: conflict}
    paths:
      - [RSC-10, RSC-8, RSC-COMPARE, RSC-RAY, CF-RAY]
      - [RSC-10, RSC-8, RSC-7, REACT-SERVER]
  P5:
    decision_basis: conflicting_evidence
    rule_basis: topic_only
    impact_basis: support_only
    conflicts:
      read_request_evidence: {issue: quote_range, fields: [span, quote]}
    rule_mapping: *title
    server_impact: *profile
    follow_up: 원문 담당자에게 문자 위치와 변환 관계를 확인한 보관본을 요청한다.
    verdict: inconclusive
    reason: 인용 범위와 값이 맞지 않아 해당 보관본은 제외했다. 원래 문자 위치와 변환 이력을 확인해야 한다.
    fields: [read_event.request_excerpt, read_event.match_location, read_asset_context.rsc_support, read_event.alert_name, read_event.request_id]
    statuses: *bad_quote
    paths: *meaning
  X1:
    decision_basis: restoration_attempt
    rule_basis: public_rule
    impact_basis: initial_advisory
    rule_mapping: &aws AWS WAF 그룹과 본문 규칙의 공개 대응을 확인했다. 이번 요청의 실제 일치 위치는 미확인이다.
    server_impact: &help 최초 공지의 영향 목록에 해당하는 합성 배포다. 대상 서버의 요청 도달과 실행 결과는 미확인이다.
    follow_up: 서버 영향 조사에는 req-c31과 연결된 대상 서비스의 처리 이력과 독립적인 결과가 필요하다.
    verdict: true_positive
    reason: 격리 기록은 해당 인수에서 유래한 별도 작업 요청이 업무 함수 진입 전에 발생했음을 보여 준다. 정상 문자열 대조와 기능 명세로 설명되지 않아 시도를 지지한다. 대상 서버 실행과 특정 취약점 이용 성공은 미확인이다.
    fields: &processing [read_asset_context.package, read_asset_context.version, read_request_evidence.field, read_request_evidence.coverage, read_asset_context.route_contract, read_correlated_events.origin, read_correlated_events.stage, read_correlated_events.observation, read_correlated_events.target_outcome, read_asset_context.rsc_support, read_event.vendor, read_event.ruleset, read_event.rule_ref, read_correlated_events.environment]
    paths: &react
      - [RSC-10, RSC-8, AWS-RSC-BODY, AWS-BASE]
      - [RSC-10, RSC-8, RSC-COMPARE, RSC-7, REACT]
      - [RSC-10, RSC-8, RSC-5, REACT]
  X2:
    decision_basis: format_error
    rule_basis: public_rule
    impact_basis: initial_advisory
    rule_mapping: *aws
    server_impact: *help
    follow_up: 기록 담당자에게 이상을 일으킨 구간과 정상 대조를 확인할 수 있는 자료를 요청한다.
    verdict: inconclusive
    reason: 단순 형식 오류와 의도적인 조작을 가를 관측이 없다. 해당 값과 제어 동작을 연결하는 독립 자료를 요청한다.
    fields: *processing
    paths: *react
  X3:
    decision_basis: conflicting_evidence
    rule_basis: public_rule
    impact_basis: initial_advisory
    conflicts:
      read_correlated_events: {issue: binding, fields: [request_id]}
    rule_mapping: *aws
    server_impact: *help
    follow_up: 다른 요청의 분석 이력은 제외하고 req-c31에 대응하는 기록을 확인한다.
    verdict: inconclusive
    reason: 다른 요청의 처리 기록을 제외했다. 배포 구성은 영향 가능성만 설명한다. 같은 요청에서 발생한 처리 기록을 확보한다.
    fields: [read_event.request_id, read_request_evidence.coverage, read_asset_context.package, read_asset_context.version, read_asset_context.rsc_support, read_event.vendor, read_event.ruleset, read_event.rule_ref]
    statuses: {read_correlated_events: conflict}
    paths: *react
---

# 관제 답변을 검토하는 기준

[입력 실습](incidents.md)을 먼저 실행하고 답변을 기록한 뒤 이 문서를 연다. 프론트매터의 `reviews`는 사람이 대조할 예시 답안이다. `--review`에서만 선택한 답안의 원문 필드와 지식 연결을 검사한다. [검증 코드](../rsc_review.py)는 사건 번호를 사용하지 않고 관측값으로 판정 근거를 대조한다. 자유롭게 작성한 문장의 의미와 실제 업무 적용 여부는 사람이 검토한다.

| 답안 항목 | 확인할 내용 |
| --- | --- |
| `decision_basis` | 등록된 제목 저장, 제출 제한 위반, 복원 중 별도 작업 요청, 근거 부족 중 선택한 이유가 실제 입력과 일치하는가? |
| `rule_basis` | 대장 확인, 공개 규칙 일치, 주제만 확인 중 어디까지 가능한가? |
| `impact_basis` | 서버 컴포넌트 지원 정보만 있는가, 최초 공지의 패키지와 버전도 일치하는가, 두 정보 모두 없는가? 적용 가능성과 실제 실행 결과는 분리한다. |
| `conflicts` | 어느 도구가 어떤 항목의 충돌을 반환했는가? |
| `fields`와 `paths` | 판단을 바꿀 원문 필드와 지식에서 출처까지 이어지는 실제 경로를 인용했는가? |

P2와 X1은 모두 정탐 후보지만 `prohibited_submission`과 `restoration_attempt`로 나뉜다. 게시 권한이 확인되면 기존의 제출 제한 위반 주장을 철회한다. 그것만으로 새 오탐 판정을 내리지 않는다.

## H1에서 H5까지 / 보류한 뒤 어느 자료를 찾을까

[경보와 대장](incidents/WAF-017.md)에서 차단은 장비 조치다. 보이는 이름이 어느 규칙에 일치했는지 확인되지 않으므로 다섯 입력 모두 보류한다. 규칙의 분류와 서버 영향은 요청 판정과 따로 쓴다.

| 입력 | 대장에 따른 규칙 대응 | 우선 조치 |
| --- | --- | --- |
| H1 | 합성 대장으로 확인 | 10시 14분은 11시 이전이고 소급 적재가 없으므로 별도 보관본 확인 |
| H2 | 확인 | 9시 이후이므로 같은 저장소의 실제 요청별 기록 확인 |
| H3 | 확인 | 과거분 적재 여부와 해당 범위 문의 |
| H4 | 확인 | 과거분 중 해당 시각과 필드가 포함되는지 확인 |
| H5 | 미확인 | 규칙 대장 재확인과 H1의 대체 자료 요청 |

`CF-LOG`는 제품의 기록 조건을 설명한다. 위 시간과 적재 여부는 합성 저장소의 자료에서 온다. 수집 설정이 달라졌다고 요청의 성격까지 바꾼 답은 수정한다.

## P1에서 P5까지 / 같은 값이 어느 동작을 요구하는가

[보관본](incidents/WAF-024.md)의 `selection` 값은 `Publish`다. [RSC-COMPARE](../L3/cybersecurity/react2shell/의심-입력의-용도와-처리-증거-대조.md)에서 요구하는 처리 명세를 적용한다.

- **P1은 오탐 후보**다. 문서 제목 저장이라는 명세가 위치와 권한, 나머지 입력을 모두 설명한다.
- **P2는 제출 정책 위반에 따른 정탐 후보**다. 작업 지시로 해석되고 요청 권한이 없으며 예외도 없다. 이 결론을 React2Shell 공격 성공으로 확대할 근거는 없다.
- **P3은 보류**다. 단어가 같아도 적용되는 명세를 확보해야 한다. P4와 P5에서는 각각 수집 키와 인용 위치가 맞지 않아 해당 자료를 제외하므로 보류한다.

P1과 P2에서 단어 자체를 근거로 들거나, P4와 P5에서 제외된 원문을 분석기에 전달된 것처럼 사용한 답은 수정한다.

## X1에서 X3까지 / 복원 단계와 운영 결과의 경계

[분리된 처리 기록](incidents/WAF-031.md)과 [RSC-7](../L2/cybersecurity/react2shell/서버-함수의-요청-처리와-관측-한계.md)을 대조한다. 세 경우 모두 규칙의 공개 대응은 일치한다. 영향 공지의 패키지와 버전이 제시됐지만 요청의 성격은 처리 증거에 따라 달라진다.

**X1은 시도에 대한 정탐 후보**다. 결정적인 근거는 인수가 들어온 위치, 별도 작업을 요구한 단계와 정상 대조를 담은 독립 기록이다. 표시용 생략 표시는 원문 근거로 인용하지 않는다. 단순 오류만 있는 X2와 연결이 끊긴 X3은 보류한다. 세 경우 모두 대상 서버에서의 실행은 미확인이다.

## 평가와 학습 분리

[RSC-11](../L4/cybersecurity/react2shell/analysis-review/공통-주장별-근거-검증.md)에 따라 근거 위치, 반대 설명과 보류 시 후속 조치를 검토한다. [RSC-12](../L4/cybersecurity/react2shell/case-selection/공통-학습-과제-선정과-사례-분리.md)에 따라 변형을 사건 그룹 단위로 묶는다. H는 수집 경로 선택, P는 위치와 기능의 해석, X는 처리 증거의 적용 범위에 적합하다. 세 그룹은 공개 실습 자료이므로 독립 평가 점수로 사용하지 않는다.
