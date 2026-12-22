---
id: RSC-F5-LOG
level: L1
type: 수집 범위
topic: RSC
origin: public_summary
waf_vendor: F5
basis: []
source_ids:
- F5-ASM-FIELDS
- F5-ASM-VIEW
status: draft
version: 0.10.0
updated: '2026-12-22'
---

# F5 BIG-IP ASM 위반 로그의 요청 조치와 시그니처 필드

BIG-IP ASM에서 `request_status`는 요청에 내린 조치이고 `sig_ids`는 시그니처 번호다. 한 요청에서 여러 위반이 관측될 수 있다. 같은 로그 행에 두 값이 있어도 각 번호에 어떤 조치를 내렸는지는 이 두 필드만으로 구분되지 않는다. (`F5-ASM-FIELDS`, Fields in ASM Violations event messages)

## 원본 필드의 의미와 한계

| 확인 대상 | 원본 필드 | 해석 범위 |
| --- | --- | --- |
| 요청 연결 | `support_id`, `unit_hostname`, `date_time`, `method`, `uri` | Support ID로 상세 기록을 찾고 장비, 시간대, 메서드와 경로를 함께 대조한다. |
| 시그니처 | `sig_ids`, `sig_names`, `staged_sig_ids` | 시험 적용 중인 시그니처는 별도 목록으로 표시될 수 있다. 목록을 합친 요약에서는 이 구분이 사라진다. |
| 정책과 위반 | `policy_name`, `policy_apply_date`, `violations`, `violation_details` | 정책 변경 시각은 정책을 마지막으로 갱신한 때다. 개별 규칙의 최초 활성화 시점까지 나타내지는 않는다. |
| 요청 보관 범위 | `request`, `is_truncated` | `truncated`는 기록된 요청이 잘렸다는 뜻이다. 잘림 필드 자체를 받지 못하면 전체 보존 여부를 알 수 없다. |
| 응답 | `request_status`, `response_code` | F5는 뒷단 서버의 응답 코드가 차단되지 않은 요청에서만 의미 있다고 명시한다. 차단 기록의 숫자로 서버 처리를 추정할 수 없다. |

이 표는 ASM 위반 이벤트의 필드 정의다. 외부 수집기가 필드를 바꾸거나 목록을 합쳤다면 원래 필드와의 대응을 확인할 수 있어야 같은 해석을 적용할 수 있다. `sig_set_names`는 시그니처 집합의 이름이므로 제품군을 나타내는 정보와 구분한다. (`F5-ASM-FIELDS`)

## 요청 상세와 일반 설명의 차이

F5의 Analyzing requests with violations 절은 `Security → Event Logs → Application → Requests`에서 한 요청을 고르면 `Request Details`에 정책, Support ID와 관련 위반이 표시된다고 설명한다. 위반 이름을 누르면 그 요청의 상세가 열리고 옆의 정보 아이콘은 위반 유형의 일반 설명을 보여 준다. 후자만으로 어떤 구간이 이 요청에서 일치했는지 확인할 수 없다. (`F5-ASM-VIEW`)

## 근거와 출처

- [F5-ASM-FIELDS / BIG-IP ASM이 외부로 보내는 위반 이벤트의 필드](../../sources/F5-ASM-FIELDS.md)
- [F5-ASM-VIEW / BIG-IP의 요청 한 건에서 위반 내역을 찾는 방법](../../sources/F5-ASM-VIEW.md)
