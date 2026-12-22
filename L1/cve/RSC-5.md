---
id: RSC-5
level: L1
type: 취약점 공지
topic: RSC
origin: public_summary
product: React Server Components
cve: CVE-2025-55182
initial_packages: [react-server-dom-webpack, react-server-dom-parcel, react-server-dom-turbopack]
initial_versions: ['19.0', '19.1.0', '19.1.1', '19.2.0']
basis: []
source_ids:
- REACT
status: draft
version: 0.6.0
updated: '2026-12-22'
---

# React 서버 컴포넌트에 대한 최초 영향 공지

React 팀의 2025년 12월 3일 공지 `REACT`에서 CVE-2025-55182의 영향 대상으로 명시한 패키지는 `react-server-dom-webpack`, `react-server-dom-parcel`, `react-server-dom-turbopack`이다. 공지에 열거된 버전은 19.0, 19.1.0, 19.1.1, 19.2.0이다.

## 적용 전제와 제외 조건

공지 도입부와 `Immediate Action Required`에 따르면 React를 서버에서 사용하지 않거나 서버 컴포넌트를 지원하는 프레임워크, 번들러 또는 플러그인을 사용하지 않는 구성은 제외된다. 직접 서버 함수를 구현하지 않았더라도 서버 컴포넌트를 지원하면 영향 가능성이 남는다.

같은 절에서 이 문제의 최초 수정 버전으로 19.0.1, 19.1.2, 19.2.1을 제시했다. 이 숫자는 이 공지의 이력이다. 실제 업데이트 대상을 정할 때는 적용 시점의 후속 공지와 프레임워크 권고를 대조해야 한다. 특정 서비스의 과거 상태는 당시 서버 배포본과 의존성 기록으로 확인한다.

## 근거와 출처

- [REACT / React Server Components 보안 공지](../../sources/REACT.md)
