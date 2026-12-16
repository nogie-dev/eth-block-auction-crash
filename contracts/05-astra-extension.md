# Contract 05 — Astra: G3 확장 데이터·분석·시각화

- 브랜치: astra/pipeline. docs/g3-extension-brief.md를 먼저 읽는다.
- 허용 경로: src/, data/derived/, data/provenance.md, reports/searcher-*.md,
  reports/auction-microstructure.md, reports/builder-economics.md,
  reports/figures/, Makefile, 테스트.
- 데이터: 기존 홈서버 원본 우선 재사용, 보완·교차 검증은 Dune 이용
  (seo 지시 2026-12-17). Dune 로그인이 필요하면 중단하고 Muse에게
  알린다. 키를 채팅으로 받지 않는다. 모든 다운로드 provenance 기록.
- 할 일: Task 1~4 분석·CSV·그림, 예비 수치 재검증, 테스트 추가.
- 완료 기준: make check 통과, 산출물 커밋, 재현 명령 기록.
