# Task Contract 02: 데이터 파이프라인 설계·사건 선정 준비 (G0~G1)

- 전체 목표: docs/brief.md 참조. Fable이 지표 정의를 검토 중(계약 01)이므로,
  정의에 의존하는 계산은 인터페이스만 잡고 확정은 G0 통합 후로 미룬다.
- 담당 워커/모델/티어: Codex GPT-6.3 Astra (T3), mac-homeserver
- 브랜치: astra/pipeline

## 목표와 완료 기준

1. 데이터 소스 실측 확인 (다운로드 가능한지, 스키마, 제한):
   - Binance 현물 1초봉 (ETHUSDT, 2026-09-15~2026-12-14) 취득 경로와 용량
   - Xatu 정규 블록·릴레이 기록 테이블, 조인 키, 최근 90일 커버리지
   - Blockscout 거래 영수증·내부 호출 API 제한 (선행 작업에서 호출 제한에 걸린 이력 있음)
   결과를 `reports/g0-astra-data-sources.md`에 출처·확인 시각과 함께 기록.
2. 사건 선정 스크립트 `src/select_event.py`: 10분 수익률 최저 구간을 찾되,
   **실행 결과(기준점)를 아직 확정하지 않는다.** 스크립트와 단위 테스트, 합성 데이터 검증까지만.
   실제 실행은 G1 동결 후 Muse 지시로 한다. (입찰 데이터 접근 금지 — 선정 편향 방지)
3. 파이프라인 골격: `src/` 구조, 재현 명령 한 줄(Makefile 또는 README), data/provenance.md 양식.
   Python 3.9.6 제약을 확인하고 venv/의존성 고정 방안을 제안한다 (설치는 레포 내부 venv까지 허용).

## 작업 범위

- 쓰기 허용: src/, reports/g0-astra-data-sources.md, data/provenance.md, Makefile, .gitignore
- 쓰기 금지: prior-2025-1010/, article/, docs/decisions.md 확정 변경, main 브랜치
- 금지: 입찰가·릴레이 데이터로 사건 후보를 평가하는 행위 일체

## 검증

- 스크립트는 합성 데이터 테스트 출력으로 증명. 소스 확인은 실제 응답 일부(행 수·스키마)로 증명.
- 다운로드한 파일은 data/provenance.md에 URL·시각·행 수·sha256 기록. 대용량 원자료는 git에 넣지 않는다.

## 중단·에스컬레이션

- 소스가 막히거나 유료 전환이 필요하면 우회하지 말고 대안과 함께 보고한다.

## 반환 형식

- 요약 / 변경 파일 / 검증 결과 (명령과 출력 요지) / 남은 리스크
