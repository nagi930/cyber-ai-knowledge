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
version: 0.9.0
updated: '2026-12-22'
---

# 모니터랩 보고서 738 / 유니코드 표기가 있는 RSC 원격 코드 실행 (3)

모니터랩 보고서 4절의 `738`은 **유니코드 표기가 붙은 RSC 원격 코드 실행 (3) 항목이다.** 유니코드는 문자를 숫자에 대응시키는 표준이다. 보고서의 분류는 해당 요청을 수집한 기록과 구분해야 한다. (`MON-EN`, `MON-REPORT`)

## 사건 기록에 옮길 때

요약에는 읽을 수 있는 글자만 남고 원래 표현은 사라졌다고 하자. 수집기가 표현을 바꿨는지 알려면 보관본과 변환 이력을 대조한다. 738이라는 번호만으로 특정 변환이 일어났거나 공격자가 의도적으로 숨겼다고 판단할 수 없다. 보관본이 없으면 원래 표현은 미확인으로 둔다.

이 번호는 보고서에서 해당 행을 찾는 참조값이다. React의 초기 영향 범위를 확인하려면 패턴 번호 대신 사용 중인 패키지 이름과 버전을 `RSC-5`에 대조한다.

## 근거와 출처

- [RSC-5 / React 서버 컴포넌트에 대한 최초 영향 공지](../cve/RSC-5.md)
- [MON-REPORT / 모니터랩 2025년 12월 React2Shell 취약점 보고서](../../sources/MON-REPORT.md)
- [MON-EN / 모니터랩 영문 보고서의 RSC 패턴과 기존 범용 패턴](../../sources/MON-EN.md)
