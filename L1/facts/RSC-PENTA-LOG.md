---
id: RSC-PENTA-LOG
level: L1
type: 수집 범위
topic: RSC
origin: public_summary
waf_vendor: Penta Security
mentions:
- CVE-2025-55182
basis:
- RSC-5
source_ids:
- PENTA-LOG
status: draft
version: 0.7.0
updated: '2026-12-22'
---

# WAPPLES 탐지 사유와 원문 구간의 출처

Control Center 설명은 URI, 시각, 규칙 등으로 탐지를 좁혀 스트림에서 탐지 부분과 사유를 확인하는 기능을 소개한다. 웹 접근 기록, 탐지 기록 및 감사 기록은 서로 다른 질문에 답한다. 요청 경로, 규칙이 지목한 이유, 정책 변경 시점을 각각 대조할 수 있다.

외부로 전송한 요약에 URI만 남았다면 원문이나 콘솔의 표시 구간이 함께 전달됐는지는 미확인이다. 이 안내는 React2Shell 전용 규칙의 번호나 탐지율을 명시하지 않는다.

## 근거와 출처

- [RSC-5 / React 서버 컴포넌트에 대한 최초 영향 공지](../cve/RSC-5.md)
- [PENTA-LOG / WAPPLES Control Center의 로그와 탐지 근거](../../sources/PENTA-LOG.md)
