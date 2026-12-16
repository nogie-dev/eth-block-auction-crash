# G3 확장 연구 브리프 (seo 지시 2026-12-17 01:29 KST)

## 목표

Searcher Competition, Builder Competition, Ethereum Block Auction
Microstructure를 중심으로 심층 실증 연구를 진행한다. 핵심 질문:
"시장 급변 상황에서 Searcher가 확보한 경제적 가치는 Builder에게 어떻게
전달되고, Builder 간 블록 경매를 통해 Proposer에게 얼마나 분배되는가?"
기고문은 이번 단계에서 작성하지 않는다. 데이터 수집·분석·검증·시각화·
선행연구·결론까지 진행하고 reports/g3-extension-final.md로 동결한다.

## 출발점 (재검증 대상)

- 사건: 2026-12-04T22:48:49Z, Binance ETH/USDT 10분 -9.48%.
  집중 ±10분, 보조 ±60분, 비교군 직전 4주 동일 요일·시간,
  2025-10-10은 별도 비교 사례.
- 기존 결과: 정규 블록 2,992개, 집중 구간 100블록, 넓은 정의 청산
  거래 382건, 직접 입금 약 3,540.37 ETH, 청산 거래 입금 약
  2,050.87 ETH(57.93%), C1 83개, 총수취 합산 지급 비율 약 44.92%.
- 주요 실행 컨트랙트 0x22330d953ae5b6e67cb0251cb55fdaa0f6b00005:
  예비 분석상 청산 거래 62건, 20블록, 송신자 19개, 직접 지급 약
  1,212.40 ETH(청산 입금의 약 59.12%), fee recipient 2개.
  동일 컨트랙트 = 동일 사업자 가정 금지.
- 주요 Safe 0x149b41b1e4c00b5f9aa34b14fd9f84cfd2f014e5:
  2025년 약 203.46 ETH, 2026년 약 887.17 ETH 수취, 2026년 기타
  유출의 약 92.61%. 역할 미확정, 임의 분류 금지.

## 접근 불가 자료 (2026-12-17 확인)

- codex/g3-followup 브랜치와 reports/g3-followup.md는 로컬·홈서버·
  원격 어디에도 없다.
- 커밋 fb7438e, 57bef8a는 접근 가능한 저장소에 없다.
- 위 예비 수치(컨트랙트·Safe·블록별 입찰)는 원본으로 재검증해
  일치·불일치를 기록한다.

## 과제

1. Searcher Market Structure: 실행 컨트랙트별 거래 수·블록 수·지급액,
   상위 점유율, HHI, Gini, 블록 내 위치, 평시 비교, 라벨 대조.
   산출물 searcher-contract-metrics.csv, searcher-concentration.csv,
   searcher-labels.csv, 그림 2장, reports/searcher-market-structure.md.
2. Searcher–Builder Relationship (최우선): bipartite graph/payment
   matrix를 거래 수·지급액·블록 수 기준으로 구성. 주소 단위와
   사업자 단위 분리, 불확실하면 Unknown. 독점·계약 단정 금지.
   산출물 searcher-builder-matrix.csv,
   searcher-builder-relationships.csv, builder-dependency.csv,
   Sankey·heatmap, reports/searcher-builder-relationship.md.
3. Block Auction Microstructure: 블록 26559865, 26559872, 26559877,
   26559891, 26559897, 26559902의 밀리초 경매 복원. 특히 26559865
   (약 290 ETH 지급, 가치 약 316 ETH, 제안자 약 3 ETH)와 26559891
   (약 197 ETH, 약 275 ETH, 약 59 ETH) 비교. 누적 최고가와 최신가
   의미론 구분. 대표 사례 3~5개 선정 근거 기록.
   산출물 auction-bids, auction-summary.csv,
   auction-builder-metrics.csv, 블록별 그림,
   reports/auction-microstructure.md.
4. Builder Economics: V, 총수취·조정 지급 비율, 고가치 블록 비교,
   Builder별 차이, 집중도·경쟁 지표와의 관계, Safe 유출 민감도,
   BuilderNet 환급 구조 조사. 순이익 확정 금지.
   산출물 builder-economics.csv, payout-sensitivity.csv,
   value-distribution.csv, 그림 2장, reports/builder-economics.md.
5. 선행연구: arXiv 2407.13931, AFT 2023 private order flow,
   ethresear.ch 17258, AFT 2025 CEX-DEX, BuilderNet refunds·public
   identity, Greenfield Capital, 관련 키워드 최신 연구. 문헌별 질문·
   데이터·방법·결론·중복·추가 확인 가능 부분.
   산출물 reports/literature-review.md, reports/research-positioning.md.

## 데이터 출처 지시 (seo, 2026-12-17)

- 데이터 출처는 Dune을 이용한다. 기존 홈서버 원본(Xatu 등)으로
  충분한 부분은 중복 수집하지 않고, Dune으로 보완·교차 검증한다.
- Dune 로그인이 필요하면 작업을 멈추고 Muse를 통해 seo에게 요청한다.
  API 키·비밀번호를 채팅으로 받지 않는다.

## 방법론 제약

G3 해석 검수(reports/g3-interpretation.md)의 제약을 유지한다:
송신자≠Searcher, 컨트랙트≠사업자, pubkey 수≠사업자 수,
fee recipient 입금≠순이익, 청산 지급≠청산 순수익, 독점 단정 금지,
릴레이 관측≠전체 경매, relay timestamp≠제안자 선택 시각,
상관≠인과, 미관측≠0, 사후 사례 명시, 넓은/좁은 정의 유지.

## 분담

- Fable: 식별 방법론, 선행연구, 가치 분배 해석, BuilderNet·order
  flow 구조, 통계 타당성·과도한 주장 검수. 확장 연구의 계획·게이트.
- Astra: 데이터 재사용·추가 수집(Dune 포함), trace 분석, 관계 집계,
  bid trace 복원, 통계, 시각화, 테스트·검증.
- Muse: 의존성·브랜치, 범위, 재현·검산, 통합, 일관성, 최종 보고.
- Neon: 원고 작성 없음, 필요 시 최종 독립 검수만.

## 최종 산출물

reports/g3-extension-final.md: 요약, 질문별 답변, 추가 발견,
Searcher 구조, Searcher–Builder 관계, microstructure, builder
economics, 집중도·탈중앙화 시사점, 선행연구 차별점, 한계,
사용 가능/금지 주장, 인용 수치·근거, 그래프 목록, 추가 수집 필요
여부, 원고 준비 완료 여부. 질문별 판정(충분히 검증됨/사례 수준/
추가 데이터 필요/공개 데이터로 검증 불가능)을 붙인다.

시각화 10종: 가격·블록가치, searcher 점유율, Sankey, heatmap,
builder별 가치 분포, 밀리초 입찰, builder별 지급 비율, 집중도-가치
관계, 평시 vs 급락 경매 지표, 대표 블록 가치 분배. 제목·단위·출처·
기간·표본 수·관측 한계·범례 포함.
