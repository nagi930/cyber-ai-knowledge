---
id: RSC-PENTA-LOG
level: L1
type: 수집 범위
topic: RSC
origin: public_summary
waf_vendor: Penta Security
mentions:
- CVE-2025-55182
basis: []
source_ids:
- PENTA-LOG
status: draft
version: 0.9.0
updated: '2026-12-22'
---

# WAPPLES 탐지 상세에서 구분할 입력 위치와 탐지 사유

WAPPLES Control Center는 데이터 스트림에서 **탐지한 부분을 색으로 표시하고 탐지 근거를 제공**한다. 색은 요청의 어느 부분을 보았는지, 근거는 어떤 이유로 탐지했는지 설명한다. 이 두 정보를 같은 탐지 건에서 읽어야 한다. (`PENTA-LOG`)

## 한 줄로 전달된 경보에서 원래 탐지 건으로

1. Control Center의 탐지 로그에서 기간과 URI를 좁힌다. 알고 있다면 출발지와 룰도 대조한다. URI는 요청의 목적지를 가리킨다. 같은 도움말 주소를 여러 사람이 열 수 있다.
2. 상세 화면에 남은 요청과 수집 기록을 맞춘다. 시간대, 서비스, 메서드, 요청을 구분할 수 있는 공통 값이 맞는지 확인한다. `request_id`는 합성 실습에서 붙인 값이다. 모든 판본이 이 이름을 쓴다고 가정하지 않는다.
3. 같은 요청을 찾았으면 표시 구간과 탐지 근거를 한 쌍으로 남긴다. 여러 룰이 있다면 각 근거가 가리킨 구간을 따로 적는다.

## 화면에서 사라지는 정보

가령 전달받은 본문이 `label=Guide`에서 끊겼다고 하자. 요청의 처음이 보인다는 뜻이다. 화면에서 색으로 표시된 부분이 어디였는지 알려 주지는 않는다. 내보낸 파일에 위치가 없다면 원래 상세 기록을 확인한다. 가려진 화면의 글자 순서를 원본문의 위치로 사용하지 않는다. (`PENTA-LOG`)

## 근거와 출처

- [PENTA-LOG / WAPPLES Control Center의 탐지 구간과 근거 표시](../../sources/PENTA-LOG.md)
