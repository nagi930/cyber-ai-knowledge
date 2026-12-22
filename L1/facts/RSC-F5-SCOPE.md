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
- F5-ASM-VIEW
status: draft
version: 0.7.0
updated: '2026-12-22'
---

# BIG-IP ASM의 갱신과 요청 상세가 알려 주는 두 가지 사실

## 시그니처 제공과 정책 적용

F5는 12월 11일 갱신된 공지에서 ASM 공격 시그니처 갱신 파일 `20251211_163605.im` 또는 이후 파일과 차단 모드 활성화를 안내한다. 그 문서가 제시한 사용 조건이다. 이전 파일에 어떤 개별 항목이 있었는지 역산하는 기준으로 쓸 수 없다. 같은 페이지의 `200012097`은 서비스 거부, `200009348`은 코드 노출 항목이다.

## 개별 요청 관측

ASM 15.0의 조회 예시는 요청 목록에서 상세와 정책, 위반을 검토하는 경로를 보여 준다. 다른 버전의 저장 형식과 외부 전송 형식은 별도로 확인해야 한다. NGINX나 Distributed Cloud 배포 문구로 이 장비의 설치를 증명할 수 없다.

## 근거와 출처

- [RSC-5 / React 서버 컴포넌트에 대한 최초 영향 공지](../cve/RSC-5.md)
- [F5-RSC / React 취약점 방어 공지와 제품별 적용 조건](../../sources/F5-RSC.md)
- [F5-ASM-VIEW / BIG-IP ASM 15.0의 요청 상세와 위반 조회](../../sources/F5-ASM-VIEW.md)
