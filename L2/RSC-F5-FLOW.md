---
id: RSC-F5-FLOW
level: L2
type: 제품 해석
topic: RSC
origin: public_summary
waf_vendor: F5
basis:
- F5-200204048
- F5-200204050
- RSC-F5-SCOPE
- RSC-F5-LOG
- RSC-F5-POLICY
- RSC-7
source_ids:
- F5-RSC
- F5-ASM-FIELDS
- F5-ASM-BLOCK
- F5-ASM-STAGING
- REACT
status: draft
version: 0.10.0
updated: '2026-12-22'
---

# F5 BIG-IP의 시그니처 일치에서 요청 조치까지의 처리 과정

**시그니처는 입력의 특징을 찾고, 보안 정책은 위반을 어떻게 처리할지 정한다.** 한 요청에 여러 위반이 생길 수 있으므로 요청 전체의 최종 조치와 개별 시그니처가 수행한 역할은 서로 다른 기록에서 확인된다. (`F5-ASM-FIELDS`, `F5-ASM-BLOCK`)

## 공개 규칙에서 적용 중인 검사까지

F5의 BIG-IP용 공개 목록은 React 서버 컴포넌트용 원격 코드 실행 시그니처(`F5-200204048`)와 Next.js용 시그니처(`F5-200204050`)를 구분한다. 이 목록은 탐지 목적을 설명한다. 대상 서비스의 서버 구성이나 어느 요청을 실제로 검사했는지는 알려 주지 않는다. (`F5-RSC`, `RSC-F5-SCOPE`)

장비에 시그니처 업데이트를 설치하면 각 정책은 설정에 따라 새 규칙을 시험하거나 적용한다. 시험 중인 규칙은 요청과 비교해도 그 판본으로 차단하지 않는다. 기존 규칙을 갱신할 때는 이전 판본이 계속 차단에 쓰일 수 있다. 같은 번호라도 판본과 적용 상태가 필요한 이유다. (`RSC-F5-POLICY`, `F5-ASM-STAGING`)

## 위반에서 최종 조치까지

| 처리 지점 | 달라지는 조건 | 로그 해석에 미치는 영향 |
| --- | --- | --- |
| 요청 검사 | 일치한 규칙이 시험 중이거나 이미 적용 중이다. | 시험 중인 판본의 일치와 적용 중인 판본의 일치를 구분해야 차단에 관여할 수 있는 쪽을 알 수 있다. |
| 위반 처리 | 정책 모드와 위반별 경보 및 차단 설정이 다르다. | 탐지를 기록하는 규칙과 차단을 지시한 규칙이 다를 수 있다. |
| 결과 기록 | 여러 위반이 요청 하나에 연결된다. | 전체 조치와 번호 목록만 남으면 어느 위반이 차단을 유발했는지 관계를 복원할 수 없다. |

`request_status`에서 확인한 결과를 모든 `sig_ids`에 일괄 적용하면 탐지에만 관여한 규칙까지 차단 사유로 잘못 기록할 수 있다. (`RSC-F5-LOG`, `F5-ASM-BLOCK`)

## 서버에서의 처리와 구분할 경계

방화벽은 요청을 검사하고, 서버는 전달받은 호출 정보를 함수와 인수로 해석한다. 두 관측은 서로 다른 처리 단계에서 생긴다. 시그니처가 가리키는 공격 유형만으로 해당 서버가 그 요청을 받았거나 값 복원 단계에서 실행까지 이어졌다고 볼 수 없다. (`RSC-7`, `REACT`)

## 근거와 출처

- [F5-200204048 / F5 BIG-IP 200204048 / React 서버 컴포넌트 원격 코드 실행 탐지 범위](../L1/rules/f5/F5-200204048.md)
- [F5-200204050 / F5 BIG-IP 200204050 / Next.js RSC 원격 코드 실행 탐지 범위](../L1/rules/f5/F5-200204050.md)
- [RSC-F5-SCOPE / F5 BIG-IP의 React2Shell 시그니처 배포 이력과 적용 범위](../L1/facts/RSC-F5-SCOPE.md)
- [RSC-F5-LOG / F5 BIG-IP ASM 위반 로그의 요청 조치와 시그니처 필드](../L1/facts/RSC-F5-LOG.md)
- [RSC-F5-POLICY / F5 BIG-IP의 차단 모드, 위반별 조치와 시그니처 시험 적용](../L1/facts/RSC-F5-POLICY.md)
- [RSC-7 / React2Shell의 서버 함수 요청 처리 원리와 관측 한계](RSC-7.md)
- [F5-RSC / F5의 React2Shell 방어 공지에서 시그니처 번호 찾기](../sources/F5-RSC.md)
- [F5-ASM-FIELDS / BIG-IP ASM이 외부로 보내는 위반 이벤트의 필드](../sources/F5-ASM-FIELDS.md)
- [F5-ASM-BLOCK / BIG-IP ASM에서 알림과 차단이 결정되는 조건](../sources/F5-ASM-BLOCK.md)
- [F5-ASM-STAGING / 시그니처를 시험하는 동안 이전 버전이 계속 작동하는 경우](../sources/F5-ASM-STAGING.md)
- [REACT / React Server Components 보안 공지](../sources/REACT.md)
