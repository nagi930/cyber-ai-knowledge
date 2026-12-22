---
id: RSC-MON-738
level: L1
type: 보고서 패턴
topic: RSC
origin: public_summary
waf_vendor: MONITORAPP
mentions:
- CVE-2025-55182
pattern_id: '738'
pattern_scope: rsc
basis:
- RSC-5
source_ids:
- MON-REPORT
- MON-EN
status: draft
version: 0.10.0
updated: '2026-12-22'
---

# 모니터랩 보고서 738 / 유니코드 표기의 의미와 한계

모니터랩 보고서의 대응 현황 4절에서 `738`은 RSC 원격 코드 실행 항목 중 `(3) - unicode`라는 표기가 붙은 행이다. 유니코드는 문자와 그에 대응하는 값을 정하는 표준이다. 여기서 확인되는 사실은 **보고서가 해당 패턴에 붙인 설명**이다. (`MON-EN`, `MON-REPORT`)

## 공개 분류와 실제 문자 표현의 차이

탐지 화면의 텍스트는 전송된 표현, 처리 중 변환한 표현 또는 수집기가 읽기 쉽게 바꾼 표현일 수 있다. 어느 단계의 값인지 확인하려면 보관본과 각 처리 구간의 변환 내역을 비교해야 한다. 번호만으로 실제 입력의 원래 표기나 변환 주체, 작성자의 의도를 추정할 근거는 없다.

문자 표현을 확인하더라도 해당 값이 서버에서 어떻게 처리됐는지는 별도 관측이 필요하다. 영향 패키지와 판본은 `RSC-5`의 범위에서 확인한다.

## 근거와 출처

- [RSC-5 / React 서버 컴포넌트에 대한 최초 영향 공지](../cve/RSC-5.md)
- [MON-REPORT / 모니터랩 2025년 12월 React2Shell 취약점 보고서](../../sources/MON-REPORT.md)
- [MON-EN / 모니터랩 영문 보고서의 RSC 패턴과 기존 범용 패턴](../../sources/MON-EN.md)
