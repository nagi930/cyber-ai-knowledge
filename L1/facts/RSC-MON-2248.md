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
version: 0.10.0
updated: '2026-12-22'
---

# 모니터랩 보고서 2248 / 기존 JavaScript 서버 측 템플릿 주입 패턴

모니터랩은 React2Shell 보고서 4절에서 `2248`을 `JavaScript Server Side Template Injection`으로 소개한다. 서버에서 문서 틀에 값을 채우는 과정에 영향을 주는 입력을 다루는 **기존 범용 패턴**이다. 보고서는 이 패턴이 React2Shell 관련 입력 일부에도 대응할 수 있다고 설명한다. (`MON-EN`, `MON-REPORT`)

## 범용 패턴이 취약점 식별에 주는 한계

방어에 활용할 수 있는 패턴의 범위가 특정 취약점보다 넓을 수 있다. 이 번호에 대응하는 일치가 확인돼도 RSC 요청인지, 영향을 받는 구성에서 처리했는지, 특정 CVE를 겨냥했는지는 별도 증거가 필요하다. `RSC-5`의 영향 조건을 이 번호의 직접 대응 목록으로 바꾸지 않는다.

반대로 범용 패턴에 일치했다는 이유로 같은 입력의 독립적인 처리 관측을 배제할 수도 없다. 번호가 제공하는 정보와 요청의 의미를 입증하는 자료는 적용 범위가 다르다.

## 근거와 출처

- [RSC-5 / React 서버 컴포넌트에 대한 최초 영향 공지](../cve/RSC-5.md)
- [MON-REPORT / 모니터랩 2025년 12월 React2Shell 취약점 보고서](../../sources/MON-REPORT.md)
- [MON-EN / 모니터랩 영문 보고서의 RSC 패턴과 기존 범용 패턴](../../sources/MON-EN.md)
