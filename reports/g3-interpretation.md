# G3 해석 검수: 쓸 수 있는 주장과 쓰면 안 되는 주장

- 작성: Claude Fable (방법론), 2026-12-15. 검수 기준 커밋: `origin/main` `b4cce5e`.
- 검수 대상: [G3 결과](g3-results.md), [G3 블록 지표](g3-block-metrics.md), [G2 관측 범위](g2-coverage.md), [결정](../docs/decisions.md).
- 이 문서는 대상 파일을 고치지 않는다. 수치 오류와 정의 불일치는 §6에 목록으로만 남긴다.

## 0. 요약

1. **수치 오류는 찾지 못했다.** 사건일 네 구간의 블록 수, 입금, V, L1 비중, 지급 비율 네 종류, 순위상관 네 개, 반전 지표 개수(6·9·7)를 [블록 표](../data/derived/block-metrics.csv)에서 다시 계산해 결과 보고서와 일치함을 확인했다(부록 A).
2. **질문 1(청산 거래와 입금)은 동결 수치로 답할 수 있다.** 다만 답의 단위는 "L1 거래가 수수료 수취 주소(FR)로 보낸 총 입금"이며, 청산 이익이나 빌더·제안자의 수입이 아니다.
3. **질문 2(지급 비율)는 방향을 한 문장으로 말할 수 없다.** 총수취 합산 비율만 비교 4주 범위 밖으로 낮고, 블록 중앙값과 순수취 기준에서는 차이가 없거나 부호가 뒤집힌다. ±60분에서는 총수취와 순수취의 방향이 반대다.
4. **질문 3(경쟁과 지급 비율의 동행)은 동결 수치로 답할 수 없다.** 경쟁 지표와 지급 비율을 블록 단위로 함께 본 통계가 동결 표에 없고, 본문 기준인 채택 시각 표본은 사건 집중 구간에서 17개 블록뿐이다.
5. **정의 불일치 12건을 §6에 적었다.** 원고 전에 결정이 필요한 것은 네 가지다: 순수취의 이름과 E2 재논의, 본문 경쟁 지표의 평가 시점(E4), "저점 직후"라는 구간 이름, D3·Q1이 요구한 표 두 개의 누락.

## 1. 검수 방법과 수치 표기

- 동결 표와 CSV에 이미 있는 수치는 **[동결]** 로 표시하고 표 위치를 적는다. 원고는 이 수치만 인용할 수 있다(D6).
- 내가 블록 표의 열을 다시 합산해 얻은 수치는 **[검수]** 로 표시한다. 계산값이며 동결 표가 아니다. 해석의 한계를 판단하는 데만 썼고, 원고에 쓰려면 Astra가 동결 표에 추가해야 한다.
- 모든 [검수] 수치는 부록 A의 스크립트 출력에서 왔다. 관측값은 CSV의 원자료 열이고, 비율·합계·순위상관은 계산값이다. 추정값은 없다.
- "범위 밖"은 사건 값이 비교 4주의 [최솟값–최댓값] 밖이라는 뜻이다. 비교 주가 4개뿐이므로 통계적 유의성을 뜻하지 않는다.
- "부호 유지"는 기준점을 −5·−1·+1·+5분 옮겨도 사건−비교 차이의 부호가 같다는 뜻이다([민감도 표](../data/derived/window-comparison.csv)).

실행한 검증 명령과 결과:

```text
make check                → Ran 63 tests, OK (skipped=6)
make g3-results-verify    → verified 14 files
shasum -a 256 data/derived/block-metrics.csv       → 38c0f351…8b7468 (결과 보고서 기재값과 일치)
shasum -a 256 data/liquidation-allowlist.json      → 99342ee4…b2c3 (블록 지표 보고서 기재값과 일치)
python3 -I g3_review.py .                          → 부록 A
```

## 2. 질문별 판정

### 질문 1. 청산 거래가 수입을 만드는가

**답할 수 있는 것**

- 사건 집중 ±10분에 넓은 L1 거래 382건이 FR로 보낸 직접 입금은 2,050.87 ETH로, 전 정규 블록 직접 입금 3,540.37 ETH의 57.93%다. 비교 4주 평균은 0.03%다 [동결].
- 이 차이는 기준점을 옮겨도 +53.77~+59.57%p로 부호가 유지된다 [동결].
- 블록 단위에서 L1 거래 수와 전달값·V의 순위상관은 0.71·0.76이다(C1 83개) [동결].

**답할 수 없는 것**

- **청산이 입금을 만들었다는 인과.** 순위상관은 같은 블록 안의 동행이다. 급락 시각에는 청산 외 차익거래도 함께 늘 수 있고, 이를 분리한 설계가 없다.
- **2,050.87 ETH가 청산 이익이라는 것.** 입금은 거래 단위로만 집계했고 청산 몫과 스왑 몫을 나누지 않았다(Q1).
- **이 입금이 빌더나 제안자의 수입이라는 것.** 같은 구간 C1에서 FR은 지급 외로 957.99 ETH를 내보냈다 [검수]. 수취자와 목적은 확인되지 않았다. L1 거래의 입금 가운데 얼마가 되돌아갔는지 알 수 없다.
- **L1 입금 비중이 제안자 지급의 몇 %인지.** 분모는 FR 직접 입금이고 제안자 지급이 아니다.

### 질문 2. 지급 비율

**답할 수 있는 것**

- 집중 ±10분 C1의 총수취 합산 비율은 44.92%이고 비교 4주는 64.46% [56.75%–72.04%]다. 범위 밖이며 부호가 유지된다 [동결].
- 하락 10분은 31.37% 대 64.05% [55.79%–72.91%]로 범위 밖이며 부호가 유지된다 [동결].
- 같은 구간의 블록 중앙값은 67.24% 대 67.98%로 비교 범위 안이고, 기준점 이동에 부호가 뒤집힌다 [동결].
- 지급 절대액은 집중 구간 C1 합계 1,542.68 ETH 대 비교 평균 0.64 ETH다 [동결, `window-metrics.csv`·`window-comparison.csv`의 `c1_pay_eth`].

**답할 수 없는 것**

- **"급락 때 지급 비율이 낮아졌다"는 일반 문장.** 낮은 것은 금액 가중 합산 비율 하나다. 중앙값과 순수취 기준 세 지표는 모두 반전 지표다.
- **빌더가 더 많이 가져갔다는 것.** 잔액은 빌더 순이익이 아니다(D4). 낮은 합산 비율은 V 상위 블록 몇 개에서 나오며, 그 블록들은 FR 유출이 크다(§5.4).
- **이후 10분의 방향.** 총수취 합산 61.21% 대 65.22%는 비교 범위 안이고 +5분 이동에서 부호가 뒤집힌다 [동결].
- **±60분의 방향.** 총수취 합산은 51.54%로 비교 범위 [54.56%–58.93%]보다 낮고, 순수취 합산은 66.55%로 비교 범위 [55.44%–63.63%]보다 높다 [동결]. 분모 선택이 결론의 방향을 정한다.

### 질문 3. 경쟁과 지급 비율의 동행

**답할 수 있는 것** (모두 BloXroute Regulated 기록 범위)

- 슬롯 시작 시점의 공개키 수 중앙값은 7개 대 9개 [8–10], 상위 두 키 격차 중앙값은 12.76% 대 1.41% [0.50%–2.53%], 최고가 선두 교체 중앙값은 2회 대 9.1회 [7.5–12]다. 셋 다 범위 밖이고 부호가 유지된다 [동결].
- 채택 시각의 최신가 선두 교체 중앙값은 106회 대 44.9회 [31–52.5]로 범위 밖이고 부호가 유지된다 [동결]. 표본은 17개 블록이다.

**답할 수 없는 것**

- **경쟁이 심해졌는지 약해졌는지.** 슬롯 시작 지표는 "더 적은 키, 더 큰 격차, 더 적은 교체"이고, 채택 시각의 보조 지표는 "더 많은 교체"다. 본문 지표(채택 시각의 공개키 수와 격차)는 비교 범위 안이거나 반전한다.
- **경쟁과 지급 비율이 함께 움직였는지.** 동결 표에는 두 지표를 블록 단위로 짝지은 통계가 없다. 구간 단위 비교는 사건 1건과 비교 4주뿐이다.
- **전체 경매의 경쟁.** 한 릴레이의 공개 기록이며, 사건일에는 그 릴레이의 관측 범위 자체가 달라졌다(§5.2).

## 3. 원고에서 쓸 수 있는 핵심 주장

표 위치의 "결과"는 [g3-results.md](g3-results.md), "지표"는 [g3-block-metrics.md](g3-block-metrics.md)다. 모든 수치는 [동결]이다.

| # | 주장 | 근거 수치 | 표 위치 | 함께 써야 하는 단서 |
|---|---|---|---|---|
| K1 | 사건 집중 ±10분의 블록 가치 합계는 비교 주의 수천 배였다. | V 합계 3,570.95 ETH 대 1.28 ETH [0.99–1.97]. V 중앙값 7.19 ETH 대 0.009 ETH. | 결과 "블록·청산·가치" | V는 FR 직접 입금과 우선순위 수수료의 합이며 빌더 이익이 아니다. |
| K2 | 넓은 정의의 청산 실행 거래가 FR 직접 입금의 절반 이상을 보냈다. | 382건, 2,050.87 ETH, 57.93%. 비교 1.5건, 0.03%. 좁은 정의 217건, 43.55%. | 결과 "블록·청산·가치" | 거래 단위 총 입금이다. 청산 몫과 스왑 몫을 나누지 않았다. 인과 표현을 쓰지 않는다. |
| K3 | 하락 10분에 비중이 더 높았고 이후 10분에 낮아졌다. | 넓은 정의 70.20% → 42.97%. 좁은 정의 63.98% → 18.65%. | 결과 "블록·청산·가치" | 두 구간 모두 기준점 이동에 부호가 유지된다. 구간 이름은 §6-1을 따른다. |
| K4 | 넓은 L1 입금의 대부분은 Aave V3와 Spark에서 나왔다. | Aave V3 단독 67.91%, Spark 단독 16.91%, 복수 프로토콜 5.46%. | 결과 "사건 집중 구간의 L1 거래별 프로토콜" | 복수 프로토콜 거래의 배분은 미확정이다. "복수 포함액" 열은 합산하지 않는다. |
| K5 | 청산 거래가 많은 블록일수록 전달값과 V의 순위가 높았다. | Spearman ρ 0.71(전달값), 0.76(V). C1 83개, L1 양수 56개. 좁은 정의 0.61·0.67. | 결과 "순위상관" | 사건 집중 구간 C1에 한정한 동행이다. 표의 "채택 입찰가"는 전달값이다(§6-3). |
| K6 | 금액 가중 총수취 지급 비율은 비교 4주 범위보다 낮았다. | 집중 44.92% 대 64.46% [56.75–72.04]. 하락 31.37% 대 64.05% [55.79–72.91]. | 결과 "C1 지급 비율", "기준점 이동 민감도" | K7과 반드시 같은 문단에 쓴다. C1만의 수치다. |
| K7 | 블록 중앙값과 순수취 기준에서는 차이가 뚜렷하지 않았다. | 총수취 중앙값 67.24% 대 67.98%. 순수취 합산 62.30% 대 65.82% [58.18–74.64]. 순수취 중앙값 70.68% 대 70.07%. | 결과 "C1 지급 비율", "집중 ±10분 · 반전 지표 6개" | 세 지표 모두 기준점 이동에 부호가 뒤집힌다. |
| K8 | 제안자 측 지급의 절대액은 크게 늘었다. | 집중 구간 C1 지급 합계 1,542.68 ETH 대 0.64 ETH [0.51–0.70]. | `window-metrics.csv`, `window-comparison.csv`의 `c1_pay_eth` | 결과 보고서 본문 표에는 없는 열이다. 지급 경로가 확인된 C1만의 합계다. |
| K9 | 같은 L1 건수의 두 블록에서 지급 비율이 크게 달랐다. | A 26559917: L1 4건, 입금 155.88 ETH, 총수취 비율 99.78%. B 26559932: L1 4건, 입금 16.43 ETH, 6.68%. | 결과 "Q5 해부 쌍", "직접 입금 대조" | 사전 규칙으로 고른 1쌍의 사례다. 일반화하지 않는다. A는 전달값 최대 블록이다(§6-2). |
| K10 | A 블록 입금의 96%가 Aave V3 청산 거래 한 건에서 나왔다. | 149.91 ETH, 96.17%. L1 4건 합계 99.09%. | 결과 "블록별 직접 입금 상위 10건" | 한 블록의 관측이다. |
| K11 | BloXroute Regulated 기록에서 슬롯 시작 시점에는 입찰한 공개키가 더 적고 상위 두 키의 격차가 더 컸다. | 공개키 7 대 9 [8–10]. 격차 12.76% 대 1.41% [0.50–2.53]. 표본 89·86개 대 92.75·91.5개. | 결과 "슬롯 시작" | 릴레이 한 곳의 공개 기록이다. 공개키 수를 빌더 수라고 쓰지 않는다. 경쟁의 강약으로 풀이하지 않는다. |
| K12 | 같은 기록에서 채택 시각 직전 2초의 최신가 선두 교체는 더 많았다. | 중앙값 106회 대 44.9회 [31–52.5]. 표본 17개 대 41.25개. | 결과 "채택 시각" | 보조 지표다. 표본 17개를 반드시 적는다. |
| K13 | 사건일에 주 릴레이의 관측 범위가 줄었다. | 정규 해시 관측 145/599(24.21%) 대 비교 887/2,393(37.07%). | [G2 관측 범위](g2-coverage.md) "Q3", "사건일 관측 범위" | 한계 문단에 쓴다. 관측 범위 변화를 경쟁 변화로 풀이하지 않는다. |
| K14 | 2025-10-10의 두 블록은 같은 계산 코드로 재현된다. | 135.55·411.53 ETH, LINK 입금 비중 74.05%, 지급 비율 85.08%. | 지표 "2025-10-10 회귀 검증" | 두 블록의 회귀 검증이다. 구간 비교 표는 없다(§6-7). |

## 4. 원고에서 쓰면 안 되는 주장

| # | 쓰면 안 되는 문장 유형 | 이유 |
|---|---|---|
| X1 | "청산이 블록 가치를 끌어올렸다", "청산 때문에 지급이 늘었다" | 인과 설계가 없다. 근거는 같은 구간·같은 블록 안의 동행뿐이다(K2, K5). |
| X2 | "경쟁이 지급 비율을 높였다/낮췄다", "경쟁과 지급 비율이 함께 움직였다" | 결정 문서의 포지셔닝 항목이 인과 주장을 금지한다. 동행조차 동결 표에 블록 단위 통계가 없다. |
| X3 | "급락 때 입찰 경쟁이 심해졌다" 또는 "약해졌다" | 평가 시점에 따라 지표의 방향이 다르고, 본문 지표는 반전하거나 비교 범위 안이다. 사건일에는 릴레이 관측 범위도 달라졌다. |
| X4 | "급락 때 제안자 지급 비율이 떨어졌다"를 단서 없이 | 총수취 합산 비율에서만 성립한다. 중앙값·순수취는 반전 지표이고 ±60분은 분모에 따라 방향이 반대다. |
| X5 | "빌더가 수취액의 55%를 남겼다", "빌더 마진이 커졌다" | D4가 잔액을 빌더 순이익으로 부르는 것을 금지한다. 집중 구간 C1의 FR 유출 957.99 ETH [검수]의 목적이 확인되지 않았다. |
| X6 | "청산 수익 2,051 ETH", "청산자가 빌더에게 낸 팁 2,051 ETH" | 거래 단위 총 입금이다. 같은 거래의 스왑 이익과 섞여 있고, 되돌아간 금액을 알 수 없다. |
| X7 | "빌더 24곳이 경쟁했다", "전체 경매에서 …" | 공개키 수는 빌더 수가 아니다(Q3). 수치는 한 릴레이의 관측 표본이다. |
| X8 | BloXroute Regulated 관측률 하락(37.07% → 24.21%)이나 Ultra Sound 입찰 기록의 등장을 시장 변화로 서술 | G2 보고서가 수집·공개 범위의 차이일 수 있다고 명시했다. |
| X9 | "순수취 기준으로 보면 지급 비율은 오히려 올랐다"(±60분)를 결론으로 | Ref는 지급 외 FR 유출 전액이고 환급인지 확인되지 않았다. 순수취가 음수인 블록이 4개 있다. |
| X10 | "저점 직후 10분", "가격이 바닥을 친 뒤" | 기준점은 최저 10분 수익률 구간의 끝이다. 분별 종가의 최저는 기준점 뒤 18분대에 있다(§6-1). |
| X11 | "A는 사건에서 가장 가치가 큰 블록" | A는 C1 중 전달값 최대 블록이다. V 최대 블록은 26559875(348.02 ETH)다 [검수]. |
| X12 | "제안자가 더 기다렸다면 …" 같은 반사실 | D5가 금지한다. |
| X13 | C3·C4 블록의 지급 비율, 또는 "제안자가 지급받지 못한 블록" | C3는 FR 단일 이체 규칙에 맞지 않았을 뿐이다. 504개 모두 수취 주소의 입금 합계가 전달값과 일치한다(지표 "C3 대조"). C4는 전달 기록 미관측이며 자체 빌드로 판정하지 않는다. |
| X14 | 그림 3으로 A·B 블록의 "채택 직전 경매"를 묘사 | A·B 모두 BloXroute Regulated의 채택 시각 관측이 없다 [검수]. 두 블록에는 슬롯 시작 지표만 있다. |

## 5. 다섯 가지 제약의 반영

### 5.1 인과 표현

- 원고에서 쓸 수 있는 동사는 "같은 구간에서 관측됐다", "순위가 함께 높았다", "비중을 차지했다"다.
- "때문에", "끌어올렸다", "유발했다", "그 결과"는 쓰지 않는다.
- 비교군은 4주뿐이다. "범위 밖"을 "유의하다"로 바꿔 쓰지 않는다.

### 5.2 릴레이 관측 범위

- 경쟁 지표는 BloXroute Regulated의 정규 부모 해시 일치 기록만 쓴다. 비교군에서 정규 해시가 관측된 블록은 37.07%, 사건일은 24.21%다 [동결].
- **채택 시각 표본은 선택된 표본이다.** 사건 집중 구간에서 채택 시각이 관측된 블록은 100개 중 17개다 [동결]. 같은 구간에서 전달 기록에 이 릴레이가 나타난 블록도 17개다 [검수]. 즉 본문 경쟁 지표는 이 릴레이로 전달된 블록만 본다.
- 이 17개 블록은 구간 V의 31.19%를 차지한다. 그중 C1 16개의 총수취 합산 비율은 31.03%이고, 관측되지 않은 C1 67개는 51.59%다 [검수]. 관측 표본과 나머지의 지급 비율이 다르므로, 채택 시각 지표를 구간 전체의 지급 비율과 나란히 놓고 풀이할 수 없다.
- 슬롯 시작 표본은 100개 중 89개로 넓다 [동결]. 다만 슬롯 시작 0ms는 경매 초반이고, 그 시점까지 이 릴레이에 기록된 입찰만 반영한다.
- 사건일 입찰 자료에는 비교군에 없던 Ultra Sound 기록이 나타났다(227/599) [동결]. 자료의 구성이 날짜에 따라 다르다.

### 5.3 C3 제외의 영향

- 지급 비율은 C1만 집계한다(E5, Q2). 사건 집중 구간은 C1 83개, C3 12개, C4 5개다 [동결].
- **사건 집중 구간에서는 영향이 작다.** C1이 구간 V의 96.17%, C3가 3.79%(135.32 ETH), C4가 0.04%를 차지한다 [검수].
- C3 12개의 전달값 합계는 55.50 ETH다. C3에 전달값을 지급으로 넣어 다시 계산한 진단 비율은 44.77%로, C1만의 44.92%와 0.15%p 차이다 [검수].
- **비교군에서는 영향이 더 크다.** 비교 주의 C3 V 비중은 집중 구간에서 4.26%~37.46%다. 11월 20일은 C3가 30개다 [검수]. 같은 진단으로 11월 20일 집중 구간은 56.74% → 54.47%, 11월 27일 ±60분은 54.56% → 48.46%로 바뀐다 [검수].
- 따라서 K6의 차이(약 −19.5%p)는 C3 처리로 뒤집히지 않는다. 다만 비교군 기준선이 C3 규칙에 따라 몇 %p 움직인다는 점을 한계로 적는다.
- 사건 ±60분의 C3 71개는 FR 경로 차액 합계가 −147.52 ETH다 [동결, 지표 "C3 대조"]. 전 구간 C3의 최대 전달값은 43.45 ETH(블록 26559974)다 [검수]. 큰 블록이 C3에 있으므로 "지급 비율 표는 전 블록이 아니다"를 표 주석에 적는다.

### 5.4 총수취와 순수취의 차이

- 집중 구간의 총수취 합산은 44.92%, 순수취 합산은 62.30%다. 격차는 17.38%p다 [동결]. 하락 10분은 31.37% 대 58.20%로 26.83%p다 [동결]. 비교 4주 평균의 격차는 1.36%p다 [동결].
- **E2는 "차이가 크면 재논의한다"고 정했다. 이 조건에 해당한다.**
- 격차의 원인은 FR 유출이다. 집중 구간 C1의 Ref 합계는 957.99 ETH로 C1 V의 27.90%다. 비교 주는 0.36%~3.49%다 [검수].
- **유출은 소수 블록에 몰려 있다.** Ref 상위 4개 블록(26559865, 26559875, 26559845, 26559870)이 788.01 ETH를 차지하고, 넷 다 하락 10분에 있다 [검수]. 이 네 블록은 V 상위 5위 안에 들며 총수취 비율은 0.96%~18.91%다 [검수].
- 집중 구간 C1의 FR은 두 주소뿐이다. `0xdadb0d80…` 9개 블록은 총수취 20.67%, 순수취 97.88%이고, `0x4838b106…` 74개 블록은 50.11%와 60.37%다 [검수]. 두 주소의 주체는 이 저장소에서 확인하지 않았다.
- V 최대 블록 하나를 빼면 총수취 합산은 49.09%, Ref 최대 블록 하나를 빼면 49.38%다 [검수]. K6은 한 블록으로 생긴 값은 아니지만 소수 블록의 영향이 크다. 중앙값이 거의 같은 이유다.
- **Ref를 "환급"으로 부를 근거가 없다.** 블록 지표 보고서는 "환급 목적은 확인하지 않았다"고 적었다. Ref는 FR의 ETH 유출에서 Pay를 뺀 전액이다.
- 순수취가 음수인 C1이 ±60분에 4개 있다 [동결]. 블록 26559909는 V 5.17 ETH, Ref 61.84 ETH다 [검수]. FR이 그 블록에서 받은 것보다 많이 내보냈으므로, 유출의 일부는 다른 블록의 수취분이다. 블록별 순수취 비율과 그 중앙값은 이 시차에 취약하다.
- **권고:** 본문은 총수취 합산(E1·E2 그대로)을 쓰되, 순수취 값을 같은 문장에 병기하고 "FR에서 지급 외로 나간 ETH를 뺀 기준"이라고 풀어 쓴다. "환급"이라는 말은 유출 수취자를 대조한 뒤에만 쓴다.

### 5.5 집중 ±10분의 민감도 반전 지표 6개

| 반전 지표 | 기준 차이 | 반전 위치 | 원고에서의 처리 |
|---|---:|---|---|
| 총수취 비율 중앙값 | −0.74%p | +1분, +5분 | "차이 없음"으로만 쓴다(K7). |
| 순수취 합산 비율 | −3.52%p | +5분 | 방향을 말하지 않는다(K7). |
| 순수취 비율 중앙값 | +0.61%p | −5분, −1분 | 방향을 말하지 않는다(K7). |
| 채택 · 상위 두 키 격차 중앙값 | −0.24%p | −5분, +5분 | 본문 경쟁 지표지만 방향을 말하지 않는다. |
| 채택 · 상위 두 키 격차 평균 | −0.28%p | −5분, +5분 | 위와 같다. |
| 채택 · 선두 교체 · 최고가 중앙값 | +2.63회 | −5분, −1분 | 방향을 말하지 않는다. 최신가 기준(K12)과 구분한다. |

- 여섯 지표의 수치와 반전 위치는 모두 [동결]이다(결과 "집중 ±10분 · 반전 지표 6개").
- 지급 비율 네 지표 중 셋이 반전하고 하나(총수취 합산)만 유지된다. 지급 비율 문단은 이 구조를 그대로 써야 한다.
- 본문 경쟁 지표(E4: 채택 시각의 공개키 수와 격차) 가운데 격차는 반전하고, 공개키 수 중앙값은 부호가 유지되지만 24 대 24.375 [23–26]로 범위 안이다 [동결].
- 하락 10분은 반전 지표가 9개, 이후 10분은 7개다 [동결]. 이후 10분에서는 총수취 합산 비율도 반전한다. 그래서 K6은 집중 구간과 하락 구간에만 쓴다.

## 6. 수치 오류와 정의 불일치 목록

수치 오류는 없다. 아래는 정의·문서 불일치다. 고치지 않았다.

| # | 항목 | 내용 | 영향 | 제안 |
|---|---|---|---|---|
| 1 | "저점 직후" 구간 이름 | D2는 "저점 직후"를 묻는다. 기준점은 최저 10분 수익률 구간의 끝(1,355.72 USDT)이다. 사건일 분별 종가의 최저는 기준점 뒤 18분대의 1,331.92, 1초 종가 최저는 20분대의 1,322.44다 [동결, `price-series.csv`]. | 높음 | 원고에서 "기준점 이후 10분"으로 쓴다. D2 문구 수정은 seo·Muse 결정. |
| 2 | Q5의 A 선정 기준 | Q5는 "최고 입찰 블록", 구현은 "양수 전달값 최대"다. V 최대 블록(26559875, 348.02 ETH, 총수취 7.94%)과 다르다 [검수]. | 중간 | A를 "제안자 지급이 가장 큰 블록"으로 부른다. |
| 3 | 순위상관의 Y 이름 | 표는 "채택 입찰가", CSV 열은 `delivered_wei`다. "채택"은 다른 표에서 BloXroute 채택 시각(17개 표본)을 뜻한다. | 중간 | "전달값"으로 통일한다. |
| 4 | "순수취"와 Ref | Q2는 "환급 유출을 범주별로 집계"라고 했다. 구현은 최상위·내부 구분뿐이고 목적은 미확인이다. E2의 재논의 조건에 해당한다(§5.4). | 높음 | 재논의 전까지 "환급" 표현 금지. 가능하면 Ref 수취자를 Dep 송신자와 대조한 열을 추가한다. |
| 5 | 본문 경쟁 지표의 평가 시점 | E4는 채택 시각을 본문으로 정했다. 사건 집중 구간 표본은 17개(하락 10, 이후 7)이고 이 릴레이로 전달된 블록에 한정된다(§5.2). | 높음 | E4를 유지할지, 슬롯 시작을 본문으로 올릴지 seo 결정이 필요하다. 임의로 고르지 않는다. |
| 6 | D3 보조 기준 누락 | "직전 28일 전체 블록 가치 분포의 백분위 병기"가 G3 산출물에 없다. | 중간 | 추가하거나 D3에서 삭제 사유를 기록한다. |
| 7 | 2025-10-10 비교 표 누락 | Q1은 "2025-10-10 수치와 직접 비교하는 표는 좁은 정의로 만든다"고 했다. 결과 보고서에는 그 표가 없고, 블록 지표 보고서에 두 블록 회귀 검증만 있다. | 중간 | 원고는 K14 범위에서만 2025-10-10을 언급한다. |
| 8 | 비교군 집계 방식 두 가지 | 블록 지표 보고서의 "비교 합계"는 4주를 합친 비율(±60분 총수취 57.39%), 결과 보고서는 주별 평균(57.26%)이다. | 낮음 | 원고는 결과 보고서의 주별 평균만 쓴다. |
| 9 | 분모의 블록 범위가 다름 | L1 입금 비중은 전 정규 블록, 지급 비율은 C1만이다. | 낮음 | 두 수치를 한 문장에서 곱하거나 잇지 않는다. |
| 10 | 프로토콜 표기 | 결과 표의 "Compound·Spark·Sky"는 허용 목록의 "Compound III·SparkLend·Sky (Maker)"다. 좁은 정의 표의 "Aave V3"는 Core 시장만이다. | 낮음 | 원고에서 처음 나올 때 정식 이름을 쓴다. |
| 11 | 결정 문서 Q1 미갱신 | Q1에 Aave V4·V2 포함(seo, 2026-12-15 02:24 KST)이 없고 허용 목록 담당이 Astra로 적혀 있다. G3 표에는 V4·V2가 들어 있다(집중 구간 단독 62.58·10.46 ETH) [동결]. | 낮음 | Muse가 Q1을 갱신한다. |
| 12 | 그림 3과 해부 쌍 | A·B에는 채택 시각 지표가 없다 [검수]. 브리프의 "밀리초 경매" 그림을 A·B로 설명할 수 없다. | 중간 | 그림 3 설명을 "릴레이 관측 표본의 구간 분포"로 한정한다. |

## 7. 한계

- [검수] 수치는 동결 블록 표의 열을 다시 합산한 계산값이다. 원본 Parquet을 다시 읽지 않았다.
- C3에 전달값을 지급으로 넣은 진단 비율은 영향의 크기를 보려는 것이다. 지급 경로를 확인한 값이 아니다.
- FR 주소의 주체, Ref의 수취자, 그림 PNG의 내용은 검수하지 않았다.
- 비교 주 4개의 범위는 분포를 대표하지 않는다. "범위 밖"은 서술일 뿐이다.

## 부록 A. 검수 스크립트와 출력

입력은 `data/derived/`의 CSV뿐이고 표준 라이브러리만 쓴다. 아래 블록을 파일로 저장해 저장소 루트에서 실행한다.

```sh
awk '/^```python$/{f=1;next} /^```$/{f=0} f' reports/g3-interpretation.md > /tmp/g3_review.py
python3 -I /tmp/g3_review.py .
```

```python
"""G3 해석 검수용 점검. 입력: data/derived/*.csv (동결 표). 표준 라이브러리만 사용.
사용: python3 -I g3_review.py <repo-root>
"""
import csv, sys, statistics as st
from fractions import Fraction as F
from collections import defaultdict, Counter
root = sys.argv[1]
E = 10**18
def rd(name):
    with open(f"{root}/data/derived/{name}", newline="") as f:
        return list(csv.DictReader(f))
B = rd("block-metrics.csv")
def I(r, k):
    return int(r[k]) if r[k] != "" else None
def eth(w, n=6):
    return f"{w / E:.{n}f}" if w is not None else "NA"
def pct(fr, n=4):
    return f"{float(fr) * 100:.{n}f}%"
WIN = {"focus": (-600, 600), "down": (-600, 0), "post": (0, 600), "full": (-3600, 3600)}
dates = sorted({r["date_utc"] for r in B})
EV = "2026-12-04"
def sel(date, lo, hi):
    return [r for r in B if r["date_utc"] == date and lo <= int(r["offset_s"]) < hi]
def med(xs):
    xs = sorted(xs); n = len(xs)
    return None if n == 0 else (xs[n // 2] if n % 2 else (xs[n // 2 - 1] + xs[n // 2]) / 2)

print("== 1. 구간 재계산 (사건일)")
for w, (lo, hi) in WIN.items():
    rows = sel(EV, lo, hi)
    c = Counter(r["block_class"] for r in rows)
    c1 = [r for r in rows if r["block_class"] == "C1"]
    dep = sum(I(r, "dep_wei") for r in rows); v = sum(I(r, "v_wei") for r in rows)
    pay = sum(I(r, "pay_wei") for r in c1); g = sum(I(r, "v_wei") for r in c1)
    ref = sum(I(r, "ref_wei") for r in c1); net = sum(I(r, "net_wei") for r in c1)
    bl1 = sum(I(r, "broad_l1_dep_wei") for r in rows); nl1 = sum(I(r, "narrow_l1_dep_wei") for r in rows)
    gm = med([F(I(r, "pay_wei"), I(r, "v_wei")) for r in c1])
    nm = med([F(I(r, "pay_wei"), I(r, "net_wei")) for r in c1])
    print(w, "blocks", len(rows), dict(c), "broadL1tx", sum(I(r, "broad_l1_tx") for r in rows),
          "narrowL1tx", sum(I(r, "narrow_l1_tx") for r in rows))
    print("   dep", eth(dep), "V", eth(v), "P", eth(v - dep), "broadL1share", pct(F(bl1, dep)), "narrowL1share", pct(F(nl1, dep)))
    print("   C1: pay", eth(pay), "gross", eth(g), "ref", eth(ref), "net", eth(net),
          "gross_ratio", pct(F(pay, g)), "net_ratio", pct(F(pay, net)), "gross_med", pct(gm), "net_med", pct(nm))

print("== 2. 클래스별 V 비중과 C3 제외 영향 (검수용 진단)")
for d in dates:
    for w in ("focus", "down", "post", "full"):
        lo, hi = WIN[w]; rows = sel(d, lo, hi)
        v = sum(I(r, "v_wei") for r in rows)
        by = defaultdict(int); dl = defaultdict(int); n = Counter()
        for r in rows:
            by[r["block_class"]] += I(r, "v_wei"); n[r["block_class"]] += 1
            if r["delivered_wei"]: dl[r["block_class"]] += I(r, "delivered_wei")
        c3 = [r for r in rows if r["block_class"] == "C3"]
        c3zero = sum(1 for r in c3 if I(r, "recipient_delta_wei") == 0)
        alt = F(dl["C1"] + dl["C3"], by["C1"] + by["C3"]) if by["C1"] + by["C3"] else None
        c1r = F(dl["C1"], by["C1"]) if by["C1"] else None
        print(d, w, "V", eth(v, 3), "| Vshare C1", pct(F(by["C1"], v), 2), "C3", pct(F(by["C3"], v), 2), "C4", pct(F(by["C4"], v), 2),
              "| C3 n", n["C3"], "recipient_delta=0:", c3zero, "C3 delivered", eth(dl["C3"], 3), "C3 V", eth(by["C3"], 3),
              "| C1 ratio", pct(c1r, 2), "C1+C3 delivered/V", pct(alt, 2))

print("== 3. 사건 집중 구간 C3·C4 블록 (V 내림차순)")
rows = sel(EV, -600, 600)
for r in sorted([r for r in rows if r["block_class"] != "C1"], key=lambda r: -I(r, "v_wei")):
    print("  ", r["block_number"], r["block_class"], "off", r["offset_s"], "V", eth(I(r, "v_wei"), 3), "delivered", eth(I(r, "delivered_wei"), 3),
          "onchain", eth(I(r, "onchain_wei"), 3), "recip_delta", r["recipient_delta_wei"], "bL1", r["broad_l1_tx"], "FR", r["fee_recipient"][:10])
print("  전 구간 C3 중 최대 delivered:", max(((I(r,"delivered_wei"), r["block_number"], r["date_utc"]) for r in B if r["block_class"]=="C3")))
print("  사건 C3 recipient_delta!=0:", sum(1 for r in B if r["block_class"]=="C3" and I(r,"recipient_delta_wei")!=0))

print("== 4. 집중도: 사건 집중 구간 C1")
c1 = [r for r in rows if r["block_class"] == "C1"]
g = sum(I(r, "v_wei") for r in c1); pay = sum(I(r, "pay_wei") for r in c1); net = sum(I(r, "net_wei") for r in c1); ref = sum(I(r,"ref_wei") for r in c1)
top = sorted(c1, key=lambda r: -I(r, "v_wei"))
cum = 0
for i, r in enumerate(top[:10], 1):
    cum += I(r, "v_wei")
    print(f"   V#{i}", r["block_number"], "off", r["offset_s"], "V", eth(I(r, "v_wei"), 3), "pay", eth(I(r, "pay_wei"), 3), "ref", eth(I(r, "ref_wei"), 3),
          "gross", pct(F(I(r, "pay_wei"), I(r, "v_wei")), 2), "cumV", pct(F(cum, g), 2), "FR", r["fee_recipient"][:10], "bL1", r["broad_l1_tx"], "adopted_obs", r["br_adopted_n_pk"] != "")
print("   Ref 상위 블록:")
for r in sorted(c1, key=lambda r: -I(r, "ref_wei"))[:8]:
    print("     ", r["block_number"], "off", r["offset_s"], "ref", eth(I(r, "ref_wei"), 3), "V", eth(I(r, "v_wei"), 3), "pay", eth(I(r, "pay_wei"), 3), "net", eth(I(r, "net_wei"), 3), "FR", r["fee_recipient"][:10])
fr = defaultdict(lambda: [0, 0, 0, 0])
for r in c1:
    a = fr[r["fee_recipient"]]; a[0] += 1; a[1] += I(r, "v_wei"); a[2] += I(r, "pay_wei"); a[3] += I(r, "ref_wei")
print("   FR별 (블록수, V, Pay, Ref, 총수취비율, 순수취비율):")
for k, a in sorted(fr.items(), key=lambda kv: -kv[1][1]):
    print("     ", k[:10], a[0], eth(a[1], 3), eth(a[2], 3), eth(a[3], 3), pct(F(a[2], a[1]), 2), pct(F(a[2], a[1] - a[3]), 2) if a[1] != a[3] else "NA")
# leave-one-out
print("   최대 V 블록 제외 총수취 합산:", pct(F(pay - I(top[0], "pay_wei"), g - I(top[0], "v_wei"))))
mr = max(c1, key=lambda r: I(r, "ref_wei"))
print("   최대 Ref 블록", mr["block_number"], "제외 총수취:", pct(F(pay - I(mr, "pay_wei"), g - I(mr, "v_wei"))), "순수취:", pct(F(pay - I(mr, "pay_wei"), net - I(mr, "net_wei"))))
neg = [r for r in c1 if I(r, "net_wei") < 0]
print("   순수취 음수 블록:", [(r["block_number"], eth(I(r, "net_wei"), 3), eth(I(r,"v_wei"),3), eth(I(r,"ref_wei"),3), eth(I(r,"pay_wei"),3)) for r in neg])
print("   순수취 음수 제외 순수취 합산:", pct(F(pay - sum(I(r, "pay_wei") for r in neg), net - sum(I(r, "net_wei") for r in neg))))
print("   Ref>0 C1:", sum(1 for r in c1 if I(r, "ref_wei") > 0), "/", len(c1), " Ref 합", eth(ref, 3), " Ref/V", pct(F(ref, g), 2))
for d in dates:
    if d == EV: continue
    cc = [r for r in sel(d, -600, 600) if r["block_class"] == "C1"]
    print("   비교", d, "Ref 합", eth(sum(I(r, "ref_wei") for r in cc), 4), "Ref/V", pct(F(sum(I(r, "ref_wei") for r in cc), sum(I(r, "v_wei") for r in cc)), 2))

print("== 5. 경쟁 지표 표본과 지급 비율 표본의 겹침 (사건)")
for w, (lo, hi) in WIN.items():
    rows = sel(EV, lo, hi)
    ad = [r for r in rows if r["br_adopted_n_pk"] != ""]
    adc1 = [r for r in ad if r["block_class"] == "C1"]
    v = sum(I(r, "v_wei") for r in rows)
    print("  ", w, "채택 관측", len(ad), "/", len(rows), "그중 C1", len(adc1), "| 관측 블록 V 비중", pct(F(sum(I(r, "v_wei") for r in ad), v), 2),
          "| 관측 블록 L1>0:", sum(1 for r in ad if I(r, "broad_l1_tx") > 0), "| 시작 관측", sum(1 for r in rows if r["br_start_n_pk"] != ""))
    if adc1:
        print("      채택 관측 C1의 총수취 합산", pct(F(sum(I(r, "pay_wei") for r in adc1), sum(I(r, "v_wei") for r in adc1)), 2),
              "vs 미관측 C1", pct(F(sum(I(r, "pay_wei") for r in rows if r["block_class"]=="C1" and r["br_adopted_n_pk"]==""), sum(I(r, "v_wei") for r in rows if r["block_class"]=="C1" and r["br_adopted_n_pk"]=="")), 2))
rel = Counter()
for r in sel(EV, -600, 600):
    for x in r["delivery_relays"].split("|") if r["delivery_relays"] else []:
        rel[x] += 1
print("   사건 집중 구간 전달 릴레이 표기:", dict(rel))
print("   delivery_relays 예:", sel(EV,-600,600)[0]["delivery_relays"])

print("== 6. 민감도 반전 지표 (window-comparison.csv)")
C = rd("window-comparison.csv")
for p in ("focus", "decline", "after", "full"):
    rev = sorted({r["metric"] for r in C if r["period"] == p and r["reversed"] == "1"})
    sc = sorted({r["metric"] for r in C if r["period"] == p and r["sign_changed"] == "1"})
    print("  ", p, "shifts", sorted({int(r["shift_s"]) for r in C if r["period"] == p}), "reversed", len(rev), rev)
    print("      sign_changed only:", sorted(set(sc) - set(rev)))
print("   metrics:", sorted({r["metric"] for r in C}))
keys = ["gross_ratio", "gross_median", "net_ratio", "net_median"]
for r in C:
    if r["period"] in ("focus", "decline", "after", "full") and r["shift_s"] == "0" and r["metric"] in keys + ["c1_pay_eth","dep_eth","broad_l1_tx","C3","br_adopted_n_pk_median","br_adopted_gap_median","br_adopted_lc_max_median","br_adopted_lc_latest_median","br_start_n_pk_median","br_start_gap_median","br_start_lc_max_median","br_start_lc_latest_median","v_sum_eth","broad_l1_dep_share"]:
        ev = float(r["event"]); lo = float(r["control_min"]); hi = float(r["control_max"])
        print("  ", r["period"], r["metric"], "event", f"{ev:.6g}", "ctrl", f"{float(r['control_mean']):.6g}", f"[{lo:.6g},{hi:.6g}]", "OUTSIDE" if ev < lo or ev > hi else "inside")

for m in ("gross_ratio", "net_ratio", "gross_median", "net_median", "br_start_n_pk_median", "br_start_gap_median", "br_start_lc_max_median", "br_adopted_lc_latest_median", "br_adopted_n_pk_median", "broad_l1_dep_share"):
    for p in ("focus", "decline", "after"):
        rr = sorted([r for r in C if r["period"] == p and r["metric"] == m], key=lambda r: int(r["shift_s"]))
        print("   shift", m, p, [(int(r["shift_s"]), round(float(r["difference"]), 4), "out" if not float(r["control_min"]) <= float(r["event"]) <= float(r["control_max"]) else "in") for r in rr])
P = [r for r in rd("price-series.csv") if r["window"] == "event"]
a = min(P, key=lambda r: float(r["min_1s_close"])); b = min(P, key=lambda r: float(r["ethusdt_close"]))
print("   1초 종가 최저:", a["start_s"], a["min_1s_close"], "| 분별 종가 최저:", b["start_s"], b["ethusdt_close"])
print("== 7. Spearman 재계산")
def rank(xs):
    o = sorted(range(len(xs)), key=lambda i: xs[i]); rk = [0.0] * len(xs); i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and xs[o[j + 1]] == xs[o[i]]: j += 1
        for k in range(i, j + 1): rk[o[k]] = (i + j) / 2 + 1
        i = j + 1
    return rk
def rho(x, y):
    rx, ry = rank(x), rank(y); mx, my = st.mean(rx), st.mean(ry)
    return sum((a - mx) * (b - my) for a, b in zip(rx, ry)) / (sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry)) ** 0.5
c1 = [r for r in sel(EV, -600, 600) if r["block_class"] == "C1"]
for xk in ("broad_l1_tx", "narrow_l1_tx"):
    for yk in ("delivered_wei", "v_wei"):
        print("  ", xk, yk, round(rho([I(r, xk) for r in c1], [I(r, yk) for r in c1]), 6))
    print("  ", xk, "payout_ratio(검수용, 동결 표 아님)", round(rho([I(r, xk) for r in c1], [F(I(r, "pay_wei"), I(r, "v_wei")) for r in c1]), 4))
print("   L1=0 C1:", sum(1 for r in c1 if I(r,"broad_l1_tx")==0), " L1 거래의 V: L1>0 블록 V 비중", pct(F(sum(I(r,"v_wei") for r in c1 if I(r,"broad_l1_tx")>0), sum(I(r,"v_wei") for r in c1)),2))

print("== 8. 10분 단위 사건일 L1·V (figure-1-timeline.csv)")
T = rd("figure-1-timeline.csv")
for lo in range(-3600, 3600, 600):
    rr = [r for r in T if lo <= int(r["start_s"]) < lo + 600]
    print("  ", lo, "broadL1", sum(int(r["broad_l1_tx"]) for r in rr), "narrowL1", sum(int(r["narrow_l1_tx"]) for r in rr), "V", round(sum(float(r["v_sum_eth"]) for r in rr), 3), "close_end", rr[-1]["ethusdt_close"])
mx = max(T, key=lambda r: int(r["broad_l1_tx"])); mv = max(T, key=lambda r: float(r["v_sum_eth"]))
print("   L1 최다 분:", mx["start_s"], mx["broad_l1_tx"], " V 최대 분:", mv["start_s"], mv["v_sum_eth"])
print("   분별 종가 최저:", min(T, key=lambda r: float(r["ethusdt_close"]))["start_s"], min(float(r["ethusdt_close"]) for r in T), "1초 최저", min(float(r["min_1s_close"]) for r in T))

print("== 9. 해부 쌍")
for bn in ("26559917", "26559932", "26559838"):
    r = next(r for r in B if r["block_number"] == bn)
    print("  ", bn, r["block_class"], "off", r["offset_s"], "V", eth(I(r, "v_wei")), "dep", eth(I(r, "dep_wei")), "pay", eth(I(r, "pay_wei")), "ref", eth(I(r, "ref_wei")), "delivered", eth(I(r, "delivered_wei")),
          "gross", r["payout_ratio"][:8], "net", r["payout_net_ratio"][:8], "FR", r["fee_recipient"][:10], "adopted_n", r["br_adopted_n_pk"], "start_n", r["br_start_n_pk"], "relays", r["delivery_relays"], "largest_src", r["dep_largest_source_share"][:6])
allc = sel(EV, -600, 600)
print("   집중 구간 전체 블록 중 최대 delivered:", max(((I(r, "delivered_wei") or 0), r["block_number"], r["block_class"]) for r in allc))
print("   집중 구간 최대 V:", max((I(r, "v_wei"), r["block_number"], r["block_class"]) for r in allc))
print("== 10. 기타")
print("   사건 100% 초과 총수취 C1:", [(r["block_number"], r["offset_s"], r["payout_ratio"][:6]) for r in B if r["date_utc"]==EV and r["block_class"]=="C1" and F(I(r,"pay_wei"),I(r,"v_wei"))>1])
print("   토큰 입금 진단 합:", sum(I(r,"token_in_count") for r in B))
print("   L2-only tx 사건 집중:", sum(I(r,"broad_l2_only_tx") for r in allc), "입금", eth(sum(I(r,"broad_l2_only_dep_wei") for r in allc),3))
```

출력(2026-12-15 실행):

```text
== 1. 구간 재계산 (사건일)
focus blocks 100 {'C1': 83, 'C4': 5, 'C3': 12} broadL1tx 382 narrowL1tx 217
   dep 3540.365856 V 3570.946136 P 30.580280 broadL1share 57.9281% narrowL1share 43.5474%
   C1: pay 1542.677929 gross 3434.101026 ref 957.987360 net 2476.113666 gross_ratio 44.9223% net_ratio 62.3024% gross_med 67.2446% net_med 70.6796%
down blocks 50 {'C1': 38, 'C4': 3, 'C3': 9} broadL1tx 183 narrowL1tx 110
   dep 1944.708035 V 1949.708854 P 5.000819 broadL1share 70.2014% narrowL1share 63.9801%
   C1: pay 588.031832 gross 1874.486920 ref 864.069555 net 1010.417365 gross_ratio 31.3703% net_ratio 58.1969% gross_med 63.9387% net_med 70.2861%
post blocks 50 {'C1': 45, 'C4': 2, 'C3': 3} broadL1tx 199 narrowL1tx 107
   dep 1595.657821 V 1621.237282 P 25.579461 broadL1share 42.9701% narrowL1share 18.6450%
   C1: pay 954.646098 gross 1559.614105 ref 93.917805 net 1465.696301 gross_ratio 61.2104% net_ratio 65.1326% gross_med 69.0643% net_med 73.3308%
full blocks 599 {'C1': 505, 'C3': 71, 'C4': 23} broadL1tx 942 narrowL1tx 570
   dep 5654.451203 V 5778.369048 P 123.917845 broadL1share 48.7446% narrowL1share 34.7076%
   C1: pay 2806.132135 gross 5444.236102 ref 1227.689153 net 4216.546949 gross_ratio 51.5432% net_ratio 66.5505% gross_med 62.3075% net_med 69.2020%
== 2. 클래스별 V 비중과 C3 제외 영향 (검수용 진단)
2026-11-06 focus V 1.019 | Vshare C1 94.12% C3 4.26% C4 1.62% | C3 n 5 recipient_delta=0: 5 C3 delivered 0.033 C3 V 0.043 | C1 ratio 72.04% C1+C3 delivered/V 72.24%
2026-11-06 down V 0.522 | Vshare C1 97.75% C3 1.37% C4 0.89% | C3 n 1 recipient_delta=0: 1 C3 delivered 0.006 C3 V 0.007 | C1 ratio 72.91% C1+C3 delivered/V 73.10%
2026-11-06 post V 0.497 | Vshare C1 90.31% C3 7.30% C4 2.39% | C3 n 4 recipient_delta=0: 4 C3 delivered 0.027 C3 V 0.036 | C1 ratio 71.04% C1+C3 delivered/V 71.33%
2026-11-06 full V 10.605 | Vshare C1 91.66% C3 6.82% C4 1.52% | C3 n 60 recipient_delta=0: 60 C3 delivered 0.481 C3 V 0.723 | C1 ratio 58.93% C1+C3 delivered/V 59.45%
2026-11-13 focus V 1.140 | Vshare C1 88.74% C3 8.98% C4 2.29% | C3 n 11 recipient_delta=0: 11 C3 delivered 0.068 C3 V 0.102 | C1 ratio 68.74% C1+C3 delivered/V 68.51%
2026-11-13 down V 0.653 | Vshare C1 88.77% C3 8.29% C4 2.93% | C3 n 6 recipient_delta=0: 6 C3 delivered 0.034 C3 V 0.054 | C1 ratio 69.78% C1+C3 delivered/V 69.14%
2026-11-13 post V 0.487 | Vshare C1 88.69% C3 9.89% C4 1.42% | C3 n 5 recipient_delta=0: 5 C3 delivered 0.034 C3 V 0.048 | C1 ratio 67.36% C1+C3 delivered/V 67.69%
2026-11-13 full V 11.337 | Vshare C1 84.17% C3 14.66% C4 1.16% | C3 n 102 recipient_delta=0: 102 C3 delivered 1.005 C3 V 1.662 | C1 ratio 56.68% C1+C3 delivered/V 57.25%
2026-11-20 focus V 1.970 | Vshare C1 58.71% C3 37.46% C4 3.82% | C3 n 30 recipient_delta=0: 30 C3 delivered 0.376 C3 V 0.738 | C1 ratio 56.74% C1+C3 delivered/V 54.47%
2026-11-20 down V 0.988 | Vshare C1 70.86% C3 24.42% C4 4.72% | C3 n 11 recipient_delta=0: 11 C3 delivered 0.123 C3 V 0.241 | C1 ratio 55.79% C1+C3 delivered/V 54.52%
2026-11-20 post V 0.982 | Vshare C1 46.49% C3 50.60% C4 2.91% | C3 n 19 recipient_delta=0: 19 C3 delivered 0.253 C3 V 0.497 | C1 ratio 58.21% C1+C3 delivered/V 54.43%
2026-11-20 full V 11.622 | Vshare C1 61.92% C3 35.39% C4 2.69% | C3 n 188 recipient_delta=0: 188 C3 delivered 2.287 C3 V 4.113 | C1 ratio 58.88% C1+C3 delivered/V 57.69%
2026-11-27 focus V 0.986 | Vshare C1 85.33% C3 12.54% C4 2.14% | C3 n 14 recipient_delta=0: 14 C3 delivered 0.075 C3 V 0.124 | C1 ratio 60.32% C1+C3 delivered/V 60.34%
2026-11-27 down V 0.580 | Vshare C1 87.60% C3 10.43% C4 1.96% | C3 n 7 recipient_delta=0: 7 C3 delivered 0.042 C3 V 0.060 | C1 ratio 57.73% C1+C3 delivered/V 58.98%
2026-11-27 post V 0.406 | Vshare C1 82.08% C3 15.54% C4 2.38% | C3 n 7 recipient_delta=0: 7 C3 delivered 0.033 C3 V 0.063 | C1 ratio 64.28% C1+C3 delivered/V 62.29%
2026-11-27 full V 9.278 | Vshare C1 72.71% C3 25.83% C4 1.46% | C3 n 83 recipient_delta=0: 83 C3 delivered 0.750 C3 V 2.396 | C1 ratio 54.56% C1+C3 delivered/V 48.46%
2026-12-04 focus V 3570.946 | Vshare C1 96.17% C3 3.79% C4 0.04% | C3 n 12 recipient_delta=0: 12 C3 delivered 55.497 C3 V 135.315 | C1 ratio 44.92% C1+C3 delivered/V 44.77%
2026-12-04 down V 1949.709 | Vshare C1 96.14% C3 3.82% C4 0.04% | C3 n 9 recipient_delta=0: 9 C3 delivered 31.372 C3 V 74.495 | C1 ratio 31.37% C1+C3 delivered/V 31.78%
2026-12-04 post V 1621.237 | Vshare C1 96.20% C3 3.75% C4 0.05% | C3 n 3 recipient_delta=0: 3 C3 delivered 24.124 C3 V 60.820 | C1 ratio 61.21% C1+C3 delivered/V 60.40%
2026-12-04 full V 5778.369 | Vshare C1 94.22% C3 5.74% C4 0.04% | C3 n 71 recipient_delta=0: 71 C3 delivered 169.796 C3 V 331.679 | C1 ratio 51.54% C1+C3 delivered/V 51.52%
== 3. 사건 집중 구간 C3·C4 블록 (V 내림차순)
   26559883 C3 off -14 V 55.553 delivered 17.868 onchain 0.000 recip_delta 0 bL1 4 FR 0x4838b106
   26559910 C3 off 310 V 52.384 delivered 21.569 onchain 0.000 recip_delta 0 bL1 1 FR 0x4838b106
   26559847 C3 off -446 V 16.535 delivered 12.565 onchain 0.000 recip_delta 0 bL1 3 FR 0x4838b106
   26559920 C3 off 430 V 7.656 delivered 1.541 onchain 0.000 recip_delta 0 bL1 0 FR 0x4838b106
   26559869 C3 off -182 V 1.563 delivered 0.332 onchain 0.326 recip_delta 0 bL1 1 FR 0x4838b106
   26559887 C4 off 34 V 0.783 delivered NA onchain NA recip_delta  bL1 5 FR 0x155a59fd
   26559906 C3 off 262 V 0.779 delivered 1.014 onchain 0.984 recip_delta 0 bL1 0 FR 0x4838b106
   26559878 C4 off -74 V 0.687 delivered NA onchain NA recip_delta  bL1 7 FR 0xc0614578
   26559852 C3 off -386 V 0.390 delivered 0.337 onchain 0.000 recip_delta 0 bL1 1 FR 0x85c2e985
   26559854 C3 off -362 V 0.175 delivered 0.142 onchain 0.141 recip_delta 0 bL1 0 FR 0xfb74767c
   26559858 C3 off -314 V 0.125 delivered 0.059 onchain 0.058 recip_delta 0 bL1 0 FR 0x4838b106
   26559837 C3 off -566 V 0.082 delivered 0.014 onchain 0.000 recip_delta 0 bL1 0 FR 0x85c2e985
   26559857 C3 off -326 V 0.042 delivered 0.033 onchain 0.000 recip_delta 0 bL1 0 FR 0x85c2e985
   26559843 C4 off -494 V 0.033 delivered NA onchain NA recip_delta  bL1 4 FR 0xc6e24599
   26559840 C3 off -530 V 0.029 delivered 0.023 onchain 0.000 recip_delta 0 bL1 0 FR 0x85c2e985
   26559914 C4 off 358 V 0.020 delivered NA onchain NA recip_delta  bL1 0 FR 0x6f376ab7
   26559836 C4 off -578 V 0.006 delivered NA onchain NA recip_delta  bL1 0 FR 0x9dd134d1
  전 구간 C3 중 최대 delivered: (43451107910551468288, '26559974', '2026-12-04')
  사건 C3 recipient_delta!=0: 0
== 4. 집중도: 사건 집중 구간 C1
   V#1 26559875 off -110 V 348.023 pay 27.635 ref 214.523 gross 7.94% cumV 10.13% FR 0x4838b106 bL1 8 adopted_obs False
   V#2 26559865 off -230 V 316.379 pay 3.047 ref 282.259 gross 0.96% cumV 19.35% FR 0xdadb0d80 bL1 9 adopted_obs True
   V#3 26559891 off 82 V 275.030 pay 59.062 ref 0.307 gross 21.47% cumV 27.36% FR 0x4838b106 bL1 3 adopted_obs True
   V#4 26559845 off -470 V 271.509 pay 51.338 ref 171.659 gross 18.91% cumV 35.26% FR 0x4838b106 bL1 13 adopted_obs False
   V#5 26559870 off -170 V 158.156 pay 19.077 ref 119.572 gross 12.06% cumV 39.87% FR 0xdadb0d80 bL1 7 adopted_obs False
   V#6 26559917 off 394 V 156.509 pay 156.161 ref 0.025 gross 99.78% cumV 44.43% FR 0x4838b106 bL1 4 adopted_obs False
   V#7 26559881 off -38 V 151.583 pay 44.898 ref 0.096 gross 29.62% cumV 48.84% FR 0x4838b106 bL1 5 adopted_obs False
   V#8 26559889 off 58 V 97.461 pay 36.731 ref 3.788 gross 37.69% cumV 51.68% FR 0x4838b106 bL1 13 adopted_obs True
   V#9 26559871 off -158 V 95.072 pay 76.259 ref 0.003 gross 80.21% cumV 54.45% FR 0x4838b106 bL1 5 adopted_obs False
   V#10 26559879 off -62 V 91.687 pay 64.742 ref 0.006 gross 70.61% cumV 57.12% FR 0x4838b106 bL1 12 adopted_obs True
   Ref 상위 블록:
      26559865 off -230 ref 282.259 V 316.379 pay 3.047 net 34.120 FR 0xdadb0d80
      26559875 off -110 ref 214.523 V 348.023 pay 27.635 net 133.500 FR 0x4838b106
      26559845 off -470 ref 171.659 V 271.509 pay 51.338 net 99.849 FR 0x4838b106
      26559870 off -170 ref 119.572 V 158.156 pay 19.077 net 38.584 FR 0xdadb0d80
      26559909 off 298 ref 61.838 V 5.173 pay 4.592 net -56.664 FR 0xdadb0d80
      26559846 off -458 ref 26.408 V 59.214 pay 31.793 net 32.807 FR 0x4838b106
      26559880 off -50 ref 15.726 V 85.834 pay 59.496 net 70.108 FR 0x4838b106
      26559872 off -146 ref 14.919 V 44.229 pay 22.043 net 29.311 FR 0x4838b106
   FR별 (블록수, V, Pay, Ref, 총수취비율, 순수취비율):
      0x4838b106 74 2828.966 1417.566 480.668 50.11% 60.37%
      0xdadb0d80 9 605.135 125.112 477.319 20.67% 97.88%
   최대 V 블록 제외 총수취 합산: 49.0928%
   최대 Ref 블록 26559865 제외 총수취: 49.3832% 순수취: 63.0481%
   순수취 음수 블록: [('26559909', '-56.664', '5.173', '61.838', '4.592')]
   순수취 음수 제외 순수취 합산: 60.7272%
   Ref>0 C1: 65 / 83  Ref 합 957.987  Ref/V 27.90%
   비교 2026-11-06 Ref 합 0.0334 Ref/V 3.49%
   비교 2026-11-13 Ref 합 0.0169 Ref/V 1.67%
   비교 2026-11-20 Ref 합 0.0286 Ref/V 2.47%
   비교 2026-11-27 Ref 합 0.0031 Ref/V 0.36%
== 5. 경쟁 지표 표본과 지급 비율 표본의 겹침 (사건)
   focus 채택 관측 17 / 100 그중 C1 16 | 관측 블록 V 비중 31.19% | 관측 블록 L1>0: 13 | 시작 관측 89
      채택 관측 C1의 총수취 합산 31.03% vs 미관측 C1 51.59%
   down 채택 관측 10 / 50 그중 C1 9 | 관측 블록 V 비중 26.57% | 관측 블록 L1>0: 7 | 시작 관측 43
      채택 관측 C1의 총수취 합산 25.58% vs 미관측 C1 33.58%
   post 채택 관측 7 / 50 그중 C1 7 | 관측 블록 V 비중 36.74% | 관측 블록 L1>0: 6 | 시작 관측 46
      채택 관측 C1의 총수취 합산 35.78% vs 미관측 C1 76.93%
   full 채택 관측 145 / 599 그중 C1 142 | 관측 블록 V 비중 26.43% | 관측 블록 L1>0: 59 | 시작 관측 543
      채택 관측 C1의 총수취 합산 40.73% vs 미관측 C1 55.76%
   사건 집중 구간 전달 릴레이 표기: {'Aestus': 45, 'BloXroute Regulated': 17, 'Titan Relay': 73, 'Ultra Sound': 74}
   delivery_relays 예: Aestus|BloXroute Regulated|Titan Relay|Ultra Sound
== 6. 민감도 반전 지표 (window-comparison.csv)
   focus shifts [-300, -60, 0, 60, 300] reversed 6 ['br_adopted_gap_mean', 'br_adopted_gap_median', 'br_adopted_lc_max_median', 'gross_median', 'net_median', 'net_ratio']
      sign_changed only: ['blocks']
   decline shifts [-300, -60, 0, 60, 300] reversed 9 ['C1', 'C3', 'br_adopted_gap_mean', 'br_adopted_gap_median', 'br_adopted_lc_max_median', 'br_adopted_n_pk_mean', 'br_start_gap_obs', 'gross_median', 'net_median']
      sign_changed only: ['br_start_lc_latest_obs', 'br_start_lc_max_obs', 'br_start_n_pk_obs', 'broad_l2_only_tx', 'c1_negative_net', 'narrow_l2_only_tx']
   after shifts [-300, -60, 0, 60, 300] reversed 7 ['br_adopted_gap_mean', 'br_adopted_gap_median', 'br_adopted_lc_max_median', 'br_start_gap_obs', 'gross_median', 'gross_ratio', 'net_ratio']
      sign_changed only: ['blocks', 'br_start_lc_latest_obs', 'br_start_lc_max_obs', 'br_start_n_pk_obs', 'c1_negative_net']
   full shifts [0] reversed 0 []
      sign_changed only: []
   metrics: ['C1', 'C2', 'C3', 'C4', 'blocks', 'br_adopted_gap_mean', 'br_adopted_gap_median', 'br_adopted_gap_obs', 'br_adopted_lc_latest_mean', 'br_adopted_lc_latest_median', 'br_adopted_lc_latest_obs', 'br_adopted_lc_max_mean', 'br_adopted_lc_max_median', 'br_adopted_lc_max_obs', 'br_adopted_n_pk_mean', 'br_adopted_n_pk_median', 'br_adopted_n_pk_obs', 'br_start_gap_mean', 'br_start_gap_median', 'br_start_gap_obs', 'br_start_lc_latest_mean', 'br_start_lc_latest_median', 'br_start_lc_latest_obs', 'br_start_lc_max_mean', 'br_start_lc_max_median', 'br_start_lc_max_obs', 'br_start_n_pk_mean', 'br_start_n_pk_median', 'br_start_n_pk_obs', 'broad_l1_dep_eth', 'broad_l1_dep_share', 'broad_l1_tx', 'broad_l2_only_tx', 'broad_l2_tx', 'c1_gross_eth', 'c1_negative_net', 'c1_net_eth', 'c1_pay_eth', 'dep_eth', 'gross_median', 'gross_ratio', 'narrow_l1_dep_eth', 'narrow_l1_dep_share', 'narrow_l1_tx', 'narrow_l2_only_tx', 'narrow_l2_tx', 'net_median', 'net_ratio', 'v_median_eth', 'v_sum_eth']
   focus C3 event 12 ctrl 15 [5,30] inside
   focus dep_eth event 3540.37 ctrl 0.488982 [0.174531,1.12868] OUTSIDE
   focus v_sum_eth event 3570.95 ctrl 1.2787 [0.985686,1.97007] OUTSIDE
   focus broad_l1_tx event 382 ctrl 1.5 [0,3] OUTSIDE
   focus broad_l1_dep_share event 0.579281 ctrl 0.000319956 [0,0.0012608] OUTSIDE
   focus c1_pay_eth event 1542.68 ctrl 0.637506 [0.507341,0.695442] OUTSIDE
   focus gross_ratio event 0.449223 ctrl 0.644615 [0.56745,0.720367] OUTSIDE
   focus gross_median event 0.672446 ctrl 0.679845 [0.65783,0.72743] inside
   focus net_ratio event 0.623024 ctrl 0.658191 [0.581819,0.746384] inside
   focus net_median event 0.706796 ctrl 0.700681 [0.668821,0.758987] inside
   focus br_adopted_n_pk_median event 24 ctrl 24.375 [23,26] inside
   focus br_adopted_gap_median event 0.0033212 ctrl 0.00574512 [0.000344854,0.0105541] inside
   focus br_adopted_lc_max_median event 21 ctrl 18.375 [16,20.5] OUTSIDE
   focus br_adopted_lc_latest_median event 106 ctrl 44.875 [31,52.5] OUTSIDE
   focus br_start_n_pk_median event 7 ctrl 9 [8,10] OUTSIDE
   focus br_start_gap_median event 0.127626 ctrl 0.0140682 [0.00497512,0.025292] OUTSIDE
   focus br_start_lc_max_median event 2 ctrl 9.125 [7.5,12] OUTSIDE
   focus br_start_lc_latest_median event 3 ctrl 14.75 [12,19] OUTSIDE
   decline C3 event 9 ctrl 6.25 [1,11] inside
   decline dep_eth event 1944.71 ctrl 0.273405 [0.0900862,0.534813] OUTSIDE
   decline v_sum_eth event 1949.71 ctrl 0.685654 [0.521679,0.988258] OUTSIDE
   decline broad_l1_tx event 183 ctrl 0.5 [0,1] OUTSIDE
   decline broad_l1_dep_share event 0.702014 ctrl 0.000616266 [0,0.00242492] OUTSIDE
   decline c1_pay_eth event 588.032 ctrl 0.365027 [0.29326,0.404372] OUTSIDE
   decline gross_ratio event 0.313703 ctrl 0.640521 [0.557919,0.729105] OUTSIDE
   decline gross_median event 0.639387 ctrl 0.65989 [0.619109,0.705943] inside
   decline net_ratio event 0.581969 ctrl 0.654422 [0.578395,0.754835] inside
   decline net_median event 0.702861 ctrl 0.690548 [0.645661,0.751833] inside
   decline br_adopted_n_pk_median event 24 ctrl 25 [24,26] inside
   decline br_adopted_gap_median event 0.00483669 ctrl 0.00887557 [0.000325342,0.0173482] inside
   decline br_adopted_lc_max_median event 18 ctrl 16.75 [15,21] inside
   decline br_adopted_lc_latest_median event 102.5 ctrl 43.75 [30,56] OUTSIDE
   decline br_start_n_pk_median event 7 ctrl 9.25 [8,10] OUTSIDE
   decline br_start_gap_median event 0.173918 ctrl 0.0149856 [0.00497512,0.0254563] OUTSIDE
   decline br_start_lc_max_median event 2 ctrl 8.25 [6,11] OUTSIDE
   decline br_start_lc_latest_median event 2 ctrl 13.625 [10,19] OUTSIDE
   after C3 event 3 ctrl 8.75 [4,19] OUTSIDE
   after dep_eth event 1595.66 ctrl 0.215577 [0.0840552,0.593865] OUTSIDE
   after v_sum_eth event 1621.24 ctrl 0.593049 [0.405791,0.981812] OUTSIDE
   after broad_l1_tx event 199 ctrl 1 [0,2] OUTSIDE
   after broad_l1_dep_share event 0.429701 ctrl 4.72813e-06 [0,1.89125e-05] OUTSIDE
   after c1_pay_eth event 954.646 ctrl 0.27248 [0.214081,0.319081] OUTSIDE
   after gross_ratio event 0.612104 ctrl 0.65221 [0.582071,0.710447] inside
   after gross_median event 0.690643 ctrl 0.697585 [0.660905,0.761262] inside
   after net_ratio event 0.651326 ctrl 0.664955 [0.586928,0.736773] inside
   after net_median event 0.733308 ctrl 0.718609 [0.661308,0.798183] inside
   after br_adopted_n_pk_median event 20 ctrl 24.125 [22,26.5] OUTSIDE
   after br_adopted_gap_median event 0.0033212 ctrl 0.00296013 [0.000484209,0.00499674] inside
   after br_adopted_lc_max_median event 21 ctrl 19.375 [17.5,20.5] OUTSIDE
   after br_adopted_lc_latest_median event 169 ctrl 44.625 [34.5,55] OUTSIDE
   after br_start_n_pk_median event 7 ctrl 9 [8,10] OUTSIDE
   after br_start_gap_median event 0.0401036 ctrl 0.0137909 [0.0064059,0.0247506] OUTSIDE
   after br_start_lc_max_median event 4 ctrl 10 [8,12] OUTSIDE
   after br_start_lc_latest_median event 4.5 ctrl 15.125 [12,19] OUTSIDE
   full C3 event 71 ctrl 108.25 [60,188] inside
   full dep_eth event 5654.45 ctrl 5.0813 [3.78984,6.25804] OUTSIDE
   full v_sum_eth event 5778.37 ctrl 10.7104 [9.27781,11.622] OUTSIDE
   full broad_l1_tx event 942 ctrl 6.5 [3,14] OUTSIDE
   full broad_l1_dep_share event 0.487446 ctrl 0.00655056 [5.43982e-06,0.0259292] OUTSIDE
   full c1_pay_eth event 2806.13 ctrl 4.76398 [3.68081,5.72855] OUTSIDE
   full gross_ratio event 0.515432 ctrl 0.572639 [0.545631,0.589325] OUTSIDE
   full gross_median event 0.623075 ctrl 0.663334 [0.645203,0.708834] OUTSIDE
   full net_ratio event 0.665505 ctrl 0.597672 [0.554395,0.636283] OUTSIDE
   full net_median event 0.69202 ctrl 0.68318 [0.65783,0.73652] inside
   full br_adopted_n_pk_median event 26 ctrl 25.5 [24,27] inside
   full br_adopted_gap_median event 0.0076037 ctrl 0.00502235 [0.000259832,0.00980402] inside
   full br_adopted_lc_max_median event 22 ctrl 19 [16,22] inside
   full br_adopted_lc_latest_median event 106 ctrl 44.875 [34,51.5] OUTSIDE
   full br_start_n_pk_median event 7 ctrl 9.25 [8,11] OUTSIDE
   full br_start_gap_median event 0.0484026 ctrl 0.0125639 [0.00689858,0.0168643] OUTSIDE
   full br_start_lc_max_median event 4 ctrl 8.75 [7,11] OUTSIDE
   full br_start_lc_latest_median event 5 ctrl 13.125 [10,18] OUTSIDE
   shift gross_ratio focus [(-300, -0.1922, 'out'), (-60, -0.2022, 'out'), (0, -0.1954, 'out'), (60, -0.1644, 'out'), (300, -0.1317, 'out')]
   shift gross_ratio decline [(-300, -0.3367, 'out'), (-60, -0.385, 'out'), (0, -0.3268, 'out'), (60, -0.2663, 'out'), (300, -0.1922, 'out')]
   shift gross_ratio after [(-300, -0.1922, 'out'), (-60, -0.0405, 'in'), (0, -0.0401, 'in'), (60, -0.0319, 'in'), (300, 0.1042, 'out')]
   shift net_ratio focus [(-300, -0.0229, 'in'), (-60, -0.044, 'in'), (0, -0.0352, 'in'), (60, -0.0039, 'in'), (300, 0.0048, 'in')]
   shift net_ratio decline [(-300, -0.0073, 'in'), (-60, -0.08, 'out'), (0, -0.0725, 'in'), (60, -0.0365, 'in'), (300, -0.0429, 'in')]
   shift net_ratio after [(-300, -0.0429, 'in'), (-60, -0.0197, 'in'), (0, -0.0136, 'in'), (60, 0.0024, 'in'), (300, 0.123, 'out')]
   shift gross_median focus [(-300, -0.0114, 'in'), (-60, -0.0164, 'in'), (0, -0.0074, 'in'), (60, 0.0058, 'in'), (300, 0.0088, 'in')]
   shift gross_median decline [(-300, -0.0597, 'out'), (-60, -0.0562, 'out'), (0, -0.0205, 'in'), (60, 0.0357, 'in'), (300, 0.0129, 'in')]
   shift gross_median after [(-300, 0.0129, 'in'), (-60, -0.0064, 'in'), (0, -0.0069, 'in'), (60, -0.0165, 'in'), (300, -0.0272, 'in')]
   shift net_median focus [(-300, -0.0031, 'in'), (-60, -0.0023, 'in'), (0, 0.0061, 'in'), (60, 0.0145, 'in'), (300, 0.0241, 'in')]
   shift net_median decline [(-300, -0.0495, 'in'), (-60, -0.0222, 'in'), (0, 0.0123, 'in'), (60, 0.0286, 'in'), (300, 0.0156, 'in')]
   shift net_median after [(-300, 0.0156, 'in'), (-60, 0.0118, 'in'), (0, 0.0147, 'in'), (60, 0.0122, 'in'), (300, 0.0379, 'in')]
   shift br_start_n_pk_median focus [(-300, -2.125, 'out'), (-60, -2.0, 'out'), (0, -2.0, 'out'), (60, -2.125, 'out'), (300, -2.125, 'out')]
   shift br_start_n_pk_median decline [(-300, -1.75, 'out'), (-60, -2.25, 'out'), (0, -2.25, 'out'), (60, -2.25, 'out'), (300, -2.0, 'out')]
   shift br_start_n_pk_median after [(-300, -2.0, 'out'), (-60, -2.0, 'out'), (0, -2.0, 'out'), (60, -2.0, 'out'), (300, -2.5, 'out')]
   shift br_start_gap_median focus [(-300, 0.1537, 'out'), (-60, 0.1141, 'out'), (0, 0.1136, 'out'), (60, 0.0909, 'out'), (300, 0.046, 'out')]
   shift br_start_gap_median decline [(-300, 0.1448, 'out'), (-60, 0.151, 'out'), (0, 0.1589, 'out'), (60, 0.162, 'out'), (300, 0.1507, 'out')]
   shift br_start_gap_median after [(-300, 0.1507, 'out'), (-60, 0.0468, 'out'), (0, 0.0263, 'out'), (60, 0.0244, 'out'), (300, 0.0047, 'in')]
   shift br_start_lc_max_median focus [(-300, -7.0, 'out'), (-60, -7.0, 'out'), (0, -7.125, 'out'), (60, -7.125, 'out'), (300, -5.125, 'out')]
   shift br_start_lc_max_median decline [(-300, -6.5, 'out'), (-60, -6.5, 'out'), (0, -6.25, 'out'), (60, -6.125, 'out'), (300, -7.5, 'out')]
   shift br_start_lc_max_median after [(-300, -7.5, 'out'), (-60, -6.5, 'out'), (0, -6.0, 'out'), (60, -5.75, 'out'), (300, -2.25, 'out')]
   shift br_adopted_lc_latest_median focus [(-300, 57.75, 'out'), (-60, 54.0, 'out'), (0, 61.125, 'out'), (60, 89.5, 'out'), (300, 78.625, 'out')]
   shift br_adopted_lc_latest_median decline [(-300, 54.25, 'out'), (-60, 56.25, 'out'), (0, 58.75, 'out'), (60, 91.625, 'out'), (300, 57.0, 'out')]
   shift br_adopted_lc_latest_median after [(-300, 57.0, 'out'), (-60, 69.5, 'out'), (0, 124.375, 'out'), (60, 70.125, 'out'), (300, 78.125, 'out')]
   shift br_adopted_n_pk_median focus [(-300, -0.5, 'in'), (-60, -0.375, 'in'), (0, -0.375, 'in'), (60, -0.75, 'in'), (300, -0.75, 'in')]
   shift br_adopted_n_pk_median decline [(-300, -1.5, 'in'), (-60, -1.375, 'in'), (0, -1.0, 'in'), (60, -1.0, 'in'), (300, -3.5, 'in')]
   shift br_adopted_n_pk_median after [(-300, -3.5, 'in'), (-60, -5.5, 'out'), (0, -4.125, 'out'), (60, -6.0, 'out'), (300, -1.5, 'in')]
   shift broad_l1_dep_share focus [(-300, 0.5957, 'out'), (-60, 0.5855, 'out'), (0, 0.579, 'out'), (60, 0.5743, 'out'), (300, 0.5377, 'out')]
   shift broad_l1_dep_share decline [(-300, 0.8355, 'out'), (-60, 0.7858, 'out'), (0, 0.7014, 'out'), (60, 0.6645, 'out'), (300, 0.5618, 'out')]
   shift broad_l1_dep_share after [(-300, 0.5618, 'out'), (-60, 0.4189, 'out'), (0, 0.4297, 'out'), (60, 0.4262, 'out'), (300, 0.4205, 'out')]
   1초 종가 최저: 1200 1322.44000000 | 분별 종가 최저: 1080 1331.92000000
== 7. Spearman 재계산
   broad_l1_tx delivered_wei 0.707949
   broad_l1_tx v_wei 0.763249
   broad_l1_tx payout_ratio(검수용, 동결 표 아님) -0.0407
   narrow_l1_tx delivered_wei 0.612503
   narrow_l1_tx v_wei 0.674726
   narrow_l1_tx payout_ratio(검수용, 동결 표 아님) -0.0594
   L1=0 C1: 27  L1 거래의 V: L1>0 블록 V 비중 96.86%
== 8. 10분 단위 사건일 L1·V (figure-1-timeline.csv)
   -3600 broadL1 7 narrowL1 1 V 4.89 close_end 1502.06000000
   -3000 broadL1 1 narrowL1 0 V 6.542 close_end 1512.93000000
   -2400 broadL1 0 narrowL1 0 V 5.457 close_end 1501.66000000
   -1800 broadL1 1 narrowL1 0 V 2.24 close_end 1500.18000000
   -1200 broadL1 5 narrowL1 1 V 2.183 close_end 1497.68000000
   -600 broadL1 183 narrowL1 110 V 1949.709 close_end 1355.72000000
   0 broadL1 199 narrowL1 107 V 1621.237 close_end 1401.44000000
   600 broadL1 194 narrowL1 119 V 564.364 close_end 1365.21000000
   1200 broadL1 125 narrowL1 63 V 665.472 close_end 1403.07000000
   1800 broadL1 123 narrowL1 95 V 382.823 close_end 1411.31000000
   2400 broadL1 72 narrowL1 59 V 290.086 close_end 1415.60000000
   3000 broadL1 32 narrowL1 15 V 283.365 close_end 1423.35000000
   L1 최다 분: -120 58  V 최대 분: -120 559.0928690450954919100
   분별 종가 최저: 1080 1331.92 1초 최저 1322.44
== 9. 해부 쌍
   26559917 C1 off 394 V 156.508512 dep 155.876357 pay 156.160564 ref 0.024693 delivered 156.160564 gross 0.997776 net 0.997934 FR 0x4838b106 adopted_n  start_n 7 relays Aestus|Titan Relay|Ultra Sound largest_src 0.9909
   26559932 C1 off 574 V 16.642802 dep 16.429279 pay 1.111077 ref 12.820943 delivered 1.111077 gross 0.066760 net 0.290716 FR 0xdadb0d80 adopted_n  start_n 7 relays Aestus|Titan Relay|Ultra Sound largest_src 0.8663
   26559838 C1 off -554 V 4.913833 dep 4.895289 pay 0.061719 ref 4.263053 delivered 0.061719 gross 0.012560 net 0.094837 FR 0x4838b106 adopted_n  start_n 5 relays Aestus|Titan Relay|Ultra Sound largest_src 0.9675
   집중 구간 전체 블록 중 최대 delivered: (156160564105010894113, '26559917', 'C1')
   집중 구간 최대 V: (348023047338506319227, '26559875', 'C1')
== 10. 기타
   사건 100% 초과 총수취 C1: [('26559618', '-3206', '1.0136'), ('26559740', '-1730', '1.0459'), ('26559748', '-1634', '2.1377'), ('26559756', '-1538', '1.0259'), ('26560144', '3118', '8.6212')]
   토큰 입금 진단 합: 0
   L2-only tx 사건 집중: 100 입금 146.934
```
