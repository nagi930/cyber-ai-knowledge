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
version: 0.9.0
updated: '2026-12-22'
---

# 모니터랩 보고서 736 / RSC 원격 코드 실행

모니터랩 보고서 4절의 `736`은 **RSC 원격 코드 실행을 명시한 항목이다.** React 서버 컴포넌트에 관한 방어를 보고서가 직접 다룬다는 근거로 쓴다. (`MON-EN`, `MON-REPORT`)

## 사건 기록에 옮길 때

분석자가 보고서에서 736을 골랐는데 장비 경보에는 차단만 보인다고 하자. 이때 “보고서에서 RSC 전용 항목을 확인했다”까지 쓴다. 장비의 동일 번호가 무엇을 뜻하는지는 당시 판본의 패턴 이름과 CVE 연결을 찾아 확인한다. 목록의 첫 항목이라는 사실은 우선순위나 기본 차단 설정을 말해 주지 않는다.

이 번호는 보고서에서 해당 행을 찾는 참조값이다. React의 초기 영향 범위를 확인하려면 패턴 번호 대신 사용 중인 패키지 이름과 버전을 `RSC-5`에 대조한다.

## 근거와 출처

- [RSC-5 / React 서버 컴포넌트에 대한 최초 영향 공지](../cve/RSC-5.md)
- [MON-REPORT / 모니터랩 2025년 12월 React2Shell 취약점 보고서](../../sources/MON-REPORT.md)
- [MON-EN / 모니터랩 영문 보고서의 RSC 패턴과 기존 범용 패턴](../../sources/MON-EN.md)
