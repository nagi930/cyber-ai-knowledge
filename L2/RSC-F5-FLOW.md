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
- RSC-7
source_ids:
- F5-RSC
- F5-ASM-VIEW
- REACT
status: draft
version: 0.7.0
updated: '2026-12-22'
---

# F5 BIG-IP / 탐지와 서버 처리의 연결

## 번호 대조가 설명하는 단계

BIG-IP의 시그니처 목록은 어떤 요청 특성을 어떤 공격 계열로 분류하는지 설명한다. 대장의 전체 번호와 제품군을 맞추면 공개 명칭을 인용할 수 있다. 개별 요청이 해당 장비의 검사 정책 아래 있었는지는 당시 가상 서버와 정책, 적용한 갱신본에 달려 있다.

## 위반과 최종 조치

요청 상세는 정책과 위반을 함께 검토할 출발점이다. 하나의 요청에 위반이 여럿일 수 있으므로 최종 차단과 개별 시그니처의 관계는 세부 기록에서 따져야 한다. 같은 페이지의 다른 제품군 갱신 시점을 이 정책의 시점으로 사용할 수 없다.

## 서버 처리와 비교할 위치

RSC-7에서 설명하는 서버 함수 인수 복원은 애플리케이션 함수가 값을 쓰기 전의 처리다. WAF에서 관측한 HTTP 구간과 복원기에 전달되는 인수는 표현이 다를 수 있다. 대응을 검토하려면 같은 요청, 같은 필드와 그 사이의 변환을 확인해야 한다. 같은 문자열의 등장만으로 처리 단계가 연결되지는 않는다.

## 근거와 출처

- [F5-200204048 / F5 BIG-IP / 200204048 / React Server Components RCE](../L1/rules/f5/F5-200204048.md)
- [F5-200204050 / F5 BIG-IP / 200204050 / Next.js RSC Remote Code Execution](../L1/rules/f5/F5-200204050.md)
- [RSC-F5-SCOPE / BIG-IP ASM의 갱신과 요청 상세가 알려 주는 두 가지 사실](../L1/facts/RSC-F5-SCOPE.md)
- [RSC-7 / React2Shell / 취약점 원리](RSC-7.md)
- [F5-RSC / React 취약점 방어 공지와 제품별 적용 조건](../sources/F5-RSC.md)
- [F5-ASM-VIEW / BIG-IP ASM 15.0의 요청 상세와 위반 조회](../sources/F5-ASM-VIEW.md)
- [REACT / React Server Components 보안 공지](../sources/REACT.md)
