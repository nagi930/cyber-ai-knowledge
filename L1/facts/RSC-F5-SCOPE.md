---
id: RSC-F5-SCOPE
level: L1
type: 제품 공지
topic: RSC
origin: public_summary
waf_vendor: F5
mentions:
- CVE-2025-55182
basis:
- RSC-5
source_ids:
- F5-RSC
- F5-ASM-UPDATE
- F5-ASM-VIEW
status: draft
version: 0.10.0
updated: '2026-12-22'
---

# F5 BIG-IP의 React2Shell 시그니처 배포 이력과 적용 범위

F5가 공개한 시그니처 배포 정보는 **어떤 제품에 어떤 갱신 파일을 안내했는지** 설명한다. 개별 장비의 설치 상태와 요청에 적용한 정책은 장비 기록에서 확인할 정보다. 같은 공지에서 제품이나 공격 유형이 다른 항목을 합치지 않는다. (`F5-RSC`)

## 공지에 함께 실린 규칙의 구분

2025년 12월 11일 갱신 공지의 BIG-IP Advanced WAF와 ASM 목록은 원격 코드 실행 관련 항목으로 `200204048`과 `200204050`을 열거한다. 같은 목록의 `200012097`은 서비스 거부, `200009348`은 서버 함수 코드 노출 관련 항목이다. 두 번호만 확인한 경우 CVE-2025-55182의 원격 코드 실행 규칙으로 분류할 근거가 없다. (`F5-RSC`, `RSC-5`)

## 갱신과 요청에 관한 세 기록

| 기록 | 확인할 수 있는 정보 | 별도로 확인할 정보 |
| --- | --- | --- |
| 공지의 BIG-IP 목록 아래 안내 | ASM 시그니처 업데이트 `20251211_163605.im` 또는 이후 파일을 적용하라는 안내 | 특정 장비의 실제 설치와 최초 도입 시점 (`F5-RSC`) |
| `Live Update`의 `Installation History` | 해당 구성 요소의 설치 날짜와 결과, 제공되는 경우 추가 및 변경 항목 | 정책에서 갱신 규칙을 어떻게 적용했는지 (`F5-ASM-UPDATE`) |
| `Request Details` | 요청에 연결된 보안 정책과 위반 목록 | 사건 당시의 위반별 차단 설정과 적용 중인 시그니처 판본 (`F5-ASM-VIEW`) |

업데이트를 마지막으로 확인한 시각과 설치가 끝난 시각은 다르다. 수동으로 올린 파일은 별도 설치가 필요하다. 공지에 적힌 파일보다 앞선 판본에서 해당 번호가 없었다고 역산할 수 없다. 설치 상세에서 신규 추가와 기존 항목 갱신을 구분해야 한다. (`F5-ASM-UPDATE`)

## 근거와 출처

- [RSC-5 / React 서버 컴포넌트에 대한 최초 영향 공지](../cve/RSC-5.md)
- [F5-RSC / F5의 React2Shell 방어 공지에서 시그니처 번호 찾기](../../sources/F5-RSC.md)
- [F5-ASM-UPDATE / BIG-IP에서 시그니처 설치 시각과 변경 내용을 확인하는 방법](../../sources/F5-ASM-UPDATE.md)
- [F5-ASM-VIEW / BIG-IP의 요청 한 건에서 위반 내역을 찾는 방법](../../sources/F5-ASM-VIEW.md)
