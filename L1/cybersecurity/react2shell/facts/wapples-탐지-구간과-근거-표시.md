---
id: RSC-PENTA-LOG
level: L1
type: knowledge
domain: cybersecurity
tags: [수집 범위]
topic: RSC
origin: public_summary
waf_vendor: Penta Security
mentions:
- CVE-2025-55182
basis: []
source_ids:
- PENTA-LOG
status: draft
version: 0.11.0
updated: '2026-12-22'
---

# WAPPLES Control Center의 탐지 구간과 탐지 근거

WAPPLES Control Center는 탐지 로그에서 **데이터 스트림 중 탐지한 부분을 색으로 구분하고 탐지 근거를 함께 제공**한다. 탐지 구간은 장비가 지목한 위치를, 탐지 근거는 그 부분을 문제로 본 이유를 설명한다. 둘을 같은 탐지 건에서 읽어야 어떤 입력을 어떤 이유로 탐지했는지 연결할 수 있다. (`PENTA-LOG`, 탐지 로그 설명)

## 검색 조건과 개별 탐지 상세

| 제공하는 정보 | 확인할 수 있는 범위 | 해석의 한계 |
| --- | --- | --- |
| 기간, 출발지, URI, 룰, 국가 등 조회 조건 | 관련된 로그 행의 범위를 좁힌다. | URI는 같은 주소로 들어온 여러 요청에 공통일 수 있다. |
| 스트림의 탐지 부분 표시 | 장비가 어떤 구간을 지목했는지 찾는다. | 강조 표시가 사라진 발췌에서 같은 위치를 복원할 수는 없다. |
| 탐지 근거 | 해당 구간을 탐지한 이유를 확인한다. | 룰이 실제로 차단을 지시했는지, 서버가 값을 어떻게 사용했는지는 별도 자료가 필요하다. |

## 전달 형식에 따른 정보 손실

제품 소개는 로그 내보내기와 웹 로그, 탐지 로그, 감사 로그를 분석하는 보고 기능을 설명한다. 내보내기를 지원한다는 설명은 외부 시스템이 표시 범위와 탐지 근거를 모두 보존한다는 보장이 아니다. 원래 탐지 상세, 내보낸 자료와 최종 화면의 수집 범위를 비교해야 어느 단계에서 정보가 빠졌는지 알 수 있다. (`PENTA-LOG`)

## 근거와 출처

- [PENTA-LOG / WAPPLES Control Center의 탐지 구간과 근거 표시](../../../../sources/PENTA-LOG.md)
