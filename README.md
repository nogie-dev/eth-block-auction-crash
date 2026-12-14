# 시장이 급락하면 이더리움 블록 경매는 어떻게 달라질까?

Decipher Medium 기고용 연구 레포. mac-homeserver `~/Desktop/workspace/eth-block-auction-crash`에서 작업한다.

- 연구계획 초안: `docs/시장급락과-이더리움-블록경매-연구계획.md`
- 작업 brief: `docs/brief.md`
- 오케스트레이션·역할·게이트: `docs/orchestration.md`
- 고정 결정·미결 사항: `docs/decisions.md`
- 워커 계약: `contracts/`
- 2025-10-10 선행 사례 원자료: `prior-2025-1010/` (읽기 전용 취급, 수정 시 사본에서)
- 기고문 원고: `article/` (결과 동결 후 Neon이 작성)

## 원칙

1. 사건 선정 기준은 입찰가를 보기 전에 동결한다 (선택 편향 방지).
2. 모든 수치는 재현 스크립트 출력에서만 인용한다. 원고에 새 수치를 만들지 않는다.
3. 관측되지 않은 것(장외 정산, 릴레이 밖 입찰)은 추정하지 않고 한계로 명시한다.
4. 원자료는 출처·수집 시각·해시를 `data/provenance.md`에 남긴다.
