---
id: RSC-F5-POLICY
level: L1
type: 정책 적용 조건
topic: RSC
origin: public_summary
waf_vendor: F5
basis: []
source_ids:
- F5-ASM-BLOCK
- F5-ASM-STAGING
- F5-ASM-UPDATE
status: draft
version: 0.10.0
updated: '2026-12-22'
---

# F5 BIG-IP의 차단 모드, 위반별 조치와 시그니처 시험 적용

BIG-IP는 새 탐지 규칙을 실제 요청과 비교하면서도 그 규칙으로는 요청을 막지 않는 기간을 둘 수 있다. 이를 **시험 적용(staging)**이라고 한다. 잘못 탐지하는 정상 요청이 있는지 살피는 기간이다. 이때에도 이미 사용 중인 다른 규칙은 같은 요청을 막을 수 있다. (`F5-ASM-STAGING`, `F5-ASM-BLOCK`)

## 정책과 규칙의 차단 조건

| 구분 | 확인할 내용 | 판단할 수 있는 범위 |
| --- | --- | --- |
| 정책의 동작 모드 | `Blocking` 또는 `Transparent` | 전자는 조건에 맞는 위반을 차단할 수 있다. 후자는 해당 정책의 위반 때문에 요청을 막지 않는다. |
| 위반이 발생했을 때의 조치 | `Alarm`과 `Block` | 경보를 남기도록 설정한 사실만으로 차단하도록 설정했다고 볼 수 없다. |
| 규칙의 적용 상태 | 사용 여부와 시험 적용 여부 | 시험 중인 버전은 일치해도 그 버전의 차단 조치를 시행하지 않는다. |

세 조건이 모두 차단 가능한 상태여도 개별 요청의 결과는 해당 요청에서 발생한 위반과 함께 확인해야 한다. (`F5-ASM-BLOCK`)

## 갱신 중 이전 버전의 적용 조건

처음 추가된 규칙과 기존 규칙의 갱신은 다르다. BIG-IP의 `Updated Signature Enforcement` 설정에 따라 새 버전을 시험하는 동안 이전 버전을 계속 적용할 수 있다. `Retain previous rule enforcement and place updated rule in staging`을 선택하면 새 판본을 적용할 때까지 이전 판본의 보호가 유지된다. 이 선택지는 처음 추가한 규칙과 이미 적용하던 규칙을 구별해야 하는 이유다. (`F5-ASM-UPDATE`, `F5-ASM-STAGING`)

이 설명은 BIG-IP ASM 문서의 기능 범위다. 사건 장비에서 어느 설정을 썼는지는 해당 정책의 이력이 있어야 확인할 수 있다.

## 근거와 출처

- [F5-ASM-BLOCK / BIG-IP ASM에서 알림과 차단이 결정되는 조건](../../sources/F5-ASM-BLOCK.md)
- [F5-ASM-STAGING / 시그니처를 시험하는 동안 이전 버전이 계속 작동하는 경우](../../sources/F5-ASM-STAGING.md)
- [F5-ASM-UPDATE / BIG-IP에서 시그니처 설치 시각과 변경 내용을 확인하는 방법](../../sources/F5-ASM-UPDATE.md)
