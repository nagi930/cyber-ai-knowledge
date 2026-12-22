---
id: RSC-PIO-NOTICE
level: L1
type: 제품 공지
topic: RSC
origin: public_summary
waf_vendor: PIOLINK
mentions:
- CVE-2025-55182
basis:
- RSC-5
source_ids:
- PIO-RSC
status: draft
version: 0.9.0
updated: '2026-12-22'
---

# WEBFRONT-K의 React2Shell 전용 시그니처 배포 범위

파이오링크는 2025년 12월 5일 **WEBFRONT-K에 React와 Next.js 원격 코드 실행 취약점 대응용 시그니처를 배포했다**고 발표했다. 시그니처는 방화벽이 요청에서 알려진 공격의 특징을 찾는 기준이다. 발표 첫 문단에는 대상 제품이, 방어 기능 설명에는 비정상적인 React 서버 컴포넌트(RSC) 요청을 찾고 악성 입력을 차단하는 용도가 나온다. (`PIO-RSC`)

## 공개 발표와 현장 대장의 연결

발표에 적힌 제품명과 취약점 설명으로 관련 자료를 찾을 수 있다. React가 공개한 최초 영향 범위는 `RSC-5`에서 확인한다. 이때 제품을 구분한다. 이름이 비슷한 WEBFRONT-KS에 같은 시그니처가 배포됐는지는 이 발표로 알 수 없다.

공지 주소 끝의 `idx=889`로 찾을 수 있는 것은 기사다. 본문에서 개별 시그니처의 전체 ID는 확인되지 않는다. 운영팀이 규칙의 이름과 번호, 갱신본이 적힌 대장을 제공하면 그때 그 규칙과 배포 내역을 대조한다. 번호를 받기 전에도 전용 시그니처를 배포했다는 사실은 보고할 수 있다.

## 근거와 출처

- [RSC-5 / React 서버 컴포넌트에 대한 최초 영향 공지](../cve/RSC-5.md)
- [PIO-RSC / 파이오링크의 WEBFRONT-K 긴급 배포 발표](../../sources/PIO-RSC.md)
