---
id: RSC-MON-736
level: L1
type: 보고서 패턴
topic: RSC
origin: public_summary
waf_vendor: MONITORAPP
mentions:
- CVE-2025-55182
pattern_id: '736'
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

# 모니터랩 보고서 736 / RSC 원격 코드 실행 탐지 항목

모니터랩의 React2Shell 보고서 4절에서 `736` 옆에는 `React Server Components Remote Code Execution`이라고 적혀 있다. 서버 컴포넌트(RSC)의 원격 코드 실행을 직접 명시하는 항목이다. 보고서의 대응 목록을 읽을 때 기존 범용 패턴과 구분할 수 있다. (`MON-EN`, `MON-REPORT`)

## 번호와 명칭이 설명하는 범위

표의 앞에 나온다는 사실은 검사 우선순위나 기본 차단 설정을 뜻하지 않는다. 같은 유형의 다른 항목을 포함하는 상위 규칙인지도 이 표만으로 알 수 없다. 실제 제품에서 같은 번호가 확인되면 해당 판본의 패턴명과 취약점 연결 근거가 있어야 동일 항목으로 대응시킬 수 있다.

번호의 의미는 탐지 목적에 한정된다. 보호 대상이 영향을 받는 서버 구성을 사용했는지는 배포 정보와 `RSC-5`의 패키지 범위를 대조할 문제다.

## 근거와 출처

- [RSC-5 / React 서버 컴포넌트에 대한 최초 영향 공지](../cve/RSC-5.md)
- [MON-REPORT / 모니터랩 2025년 12월 React2Shell 취약점 보고서](../../sources/MON-REPORT.md)
- [MON-EN / 모니터랩 영문 보고서의 RSC 패턴과 기존 범용 패턴](../../sources/MON-EN.md)
