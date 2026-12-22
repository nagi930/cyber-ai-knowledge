---
id: RSC-MON-2248
level: L1
type: 보고서 패턴
topic: RSC
origin: public_summary
waf_vendor: MONITORAPP
mentions:
- CVE-2025-55182
pattern_id: '2248'
pattern_scope: generic
basis:
- RSC-5
source_ids:
- MON-REPORT
- MON-EN
status: draft
version: 0.9.0
updated: '2026-12-22'
---

# 모니터랩 보고서 2248 / 기존 JavaScript 서버 측 템플릿 주입 패턴

모니터랩 보고서 4절의 `2248`은 **서버가 문서 틀에 값을 채우는 기능을 겨냥한 입력을 다루는 범용 항목이다.** 모니터랩은 이 패턴을 React2Shell에 대응할 수 있는 기존 수단으로 소개했다. 다른 세 항목처럼 이름에서 RSC를 특정하지 않는다. (`MON-EN`, `MON-REPORT`)

## 사건 기록에 옮길 때

분석자가 보고서에서 736 대신 2248을 참고했다면 보고서 근거를 “기존 범용 패턴”으로 바꾼다. 이 번호만으로 취약점 번호를 정할 수 없다. 반대로 같은 요청의 RSC 처리 기록이 따로 있다면 범용이라는 이유로 그 관측을 지우지도 않는다.

이 번호는 보고서에서 해당 행을 찾는 참조값이다. React의 초기 영향 범위를 확인하려면 패턴 번호 대신 사용 중인 패키지 이름과 버전을 `RSC-5`에 대조한다.

## 근거와 출처

- [RSC-5 / React 서버 컴포넌트에 대한 최초 영향 공지](../cve/RSC-5.md)
- [MON-REPORT / 모니터랩 2025년 12월 React2Shell 취약점 보고서](../../sources/MON-REPORT.md)
- [MON-EN / 모니터랩 영문 보고서의 RSC 패턴과 기존 범용 패턴](../../sources/MON-EN.md)
