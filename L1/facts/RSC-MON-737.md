---
id: RSC-MON-737
level: L1
type: 보고서 패턴
topic: RSC
origin: public_summary
waf_vendor: MONITORAPP
mentions:
- CVE-2025-55182
pattern_id: '737'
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

# 모니터랩 보고서 737 / RSC 원격 코드 실행 (2)

모니터랩 보고서 4절의 `737`은 **RSC 원격 코드 실행 이름 뒤에 (2)가 붙은 별도 항목이다.** 736과 같은 공격 유형을 가리키지만 표의 행은 서로 다르다. (`MON-EN`, `MON-REPORT`)

## 사건 기록에 옮길 때

대장에는 737만 있고 인계서에는 736이라고 적혔다면 두 값을 보존하고 근거를 다시 대조한다. 이름이 비슷하다는 이유로 하나로 합치면 어느 항목을 확인했는지 추적할 수 없다. (2)라는 표기에서 이전 패턴의 교체 여부나 두 번째 공격 단계를 추정하지 않는다.

이 번호는 보고서에서 해당 행을 찾는 참조값이다. React의 초기 영향 범위를 확인하려면 패턴 번호 대신 사용 중인 패키지 이름과 버전을 `RSC-5`에 대조한다.

## 근거와 출처

- [RSC-5 / React 서버 컴포넌트에 대한 최초 영향 공지](../cve/RSC-5.md)
- [MON-REPORT / 모니터랩 2025년 12월 React2Shell 취약점 보고서](../../sources/MON-REPORT.md)
- [MON-EN / 모니터랩 영문 보고서의 RSC 패턴과 기존 범용 패턴](../../sources/MON-EN.md)
