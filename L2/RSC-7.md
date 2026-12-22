---
id: RSC-7
level: L2
type: 취약점 원리
topic: RSC
origin: public_summary
attack: React2Shell
aliases:
- React2Shell
- React Server Components
- React 서버 컴포넌트
- 역직렬화
- CWE-502
basis:
- RSC-5
source_ids:
- REACT
- CWE-502
status: draft
version: 0.2.0
updated: '2026-12-22'
---

# React2Shell / 취약점 원리

React가 HTTP 요청을 서버 함수 호출과 인수로 복원하는 과정에 결함이 있어 인증 전 원격 코드 실행으로 이어질 수 있다. 서버 함수를 직접 작성하지 않아도 서버 컴포넌트 지원 환경은 영향을 받을 수 있다. 브라우저에서만 React를 쓴다면 이 조건에 해당하지 않는다.

## 근거와 출처

- [RSC-5 / React 서버 컴포넌트에 대한 최초 영향 공지](../L1/cve/RSC-5.md)
- [REACT / React Server Components 보안 공지](../sources/REACT.md)
- [CWE-502 / CWE-502 / 5.1](../sources/CWE-502.md)
