---
id: SSRF-SELECT
level: L4
type: 학습 사례 선정
topic: SSRF
origin: proposed
task: select
basis:
- SSRF-DECIDE
- SSRF-EXCEPT
source_ids: []
status: draft
version: 0.4.0
updated: '2026-12-22'
---

# 서버 측 요청 위조 / 학습 사례 선정

`SSRF-DECIDE`와 `SSRF-EXCEPT`를 대조해 같은 주소와 같은 정책에서 입력의 처리 방식이 달라지는 합성 쌍을 우선 검토한다. 의심 필드, 처리 명세, 실제 적용되는 제한, 승인 범위와 정상 문맥을 입력에서 확인한다. 판정과 해설, 처리 단계에 대한 평가 기준은 분리한다.

처리 명세를 지운 변형은 필수 증거를 고르는 과제로 검토한다. 명세가 상충할 때는 적용 배포를 확인하는 이유가 답에 있어야 한다. 실제 송신이 입증되지 않은 요청을 연결 성공의 정답으로 쓰지 않는다.

같은 원본의 변형은 한 그룹으로 묶는다. 새 서비스 사례가 기존 사례와 같은 내용의 표현 변경이면 별도 평가 그룹으로 나누지 않는다. 배정 이력이 미상이라면 검토 대기로 남긴다.

## 근거와 출처

- [SSRF-DECIDE / 서버 측 요청 위조 / 요청을 구분하는 근거](../../L3/SSRF-DECIDE.md)
- [SSRF-EXCEPT / 서버 측 요청 위조 / 오판하기 쉬운 경우](../../L3/SSRF-EXCEPT.md)
