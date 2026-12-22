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
version: 0.8.0
updated: '2026-12-22'
---

# F5 로그에서 차단 결과와 탐지 규칙을 어디서 구별할까?

BIG-IP ASM의 위반 로그에서 `request_status`는 요청에 내린 조치다. `sig_ids`는 탐지 규칙의 번호다. 두 값이 같은 줄에 있어도 **어느 규칙이 차단을 지시했는지**까지 알려 주지는 않는다. 한 요청에 위반이 여러 건 있을 수 있기 때문이다. (`F5-ASM-FIELDS`, `F5-ASM-VIEW`)

## 경보 요약과 원래 기록을 맞춰 읽는 법

아래는 F5의 ASM 위반 이벤트 필드 표를 읽는 방법이다. 전달 설정과 수집기에 따라 일부 값만 남을 수 있다. (`F5-ASM-FIELDS`)

| 궁금한 점 | 먼저 볼 필드 | 읽을 때 주의할 점 |
| --- | --- | --- |
| 같은 요청을 보고 있나? | `support_id`, `unit_hostname`, `date_time`, `method`, `uri` | Support ID는 요청을 찾는 단서다. 장비, 시간대, 메서드와 경로를 함께 확인한다. |
| 어떤 규칙이 표시됐나? | `sig_ids`, `sig_names`, `staged_sig_ids` | 시험 적용 중인 규칙은 별도 목록에 표시할 수 있다. 두 번호 목록을 합치면 이 차이가 사라진다. |
| 어떤 정책과 위반이었나? | `policy_name`, `violations`, `violation_details` | `policy_apply_date`는 정책의 마지막 갱신 시각이다. 특정 규칙을 처음 켠 시각은 알 수 없다. |
| 보이는 요청이 전부인가? | `request`, `is_truncated` | `truncated`라면 저장한 요청이 잘렸다. 잘림 표시가 전달되지 않았더라도 전체를 보존했다고 단정할 수 없다. |
| 운영 서버가 응답했나? | `request_status`, `response_code` | F5는 차단되지 않은 요청에서만 이 응답 코드를 뒷단 서버의 응답으로 해석하도록 설명한다. 차단 기록의 숫자로 실행 성공이나 실패를 판단하지 않는다. |

## 현장에서 요청 상세를 찾는 위치

BIG-IP 관리 화면의 `Security → Event Logs → Application → Requests`에서 해당 요청을 고른다. `Request Details`에서 정책과 Support ID를 확인한다. 위반 이름을 누르면 그 요청의 위반 상세가 열린다. 옆의 정보 아이콘은 일반적인 위반 설명을 보여 준다. 실제로 기록된 구간이 필요할 때 두 화면을 구별한다. (`F5-ASM-VIEW`)

이 저장소의 합성 경보는 제품별 비교를 위해 `action`과 `rule_ref`라는 이름을 쓴다. 이 값들만 받았다면 원래 번호가 어느 목록에 있었는지 알 수 없다. 특히 이 저장소의 제품군 이름과 F5 로그의 시그니처 집합 이름(`sig_set_names`)은 용도가 다르다.

## 근거와 출처

- [F5-ASM-FIELDS / BIG-IP ASM이 외부로 보내는 위반 이벤트의 필드](../../sources/F5-ASM-FIELDS.md)
- [F5-ASM-VIEW / BIG-IP의 요청 한 건에서 위반 내역을 찾는 방법](../../sources/F5-ASM-VIEW.md)
