# G0 방법론 검토 (계약 01)

- 작성: Claude Fable · 브랜치 `fable/methodology` · 2026-12-14
- 검토 대상: `docs/시장급락과-이더리움-블록경매-연구계획.md`(이하 초안), `docs/decisions.md` D1~D6·Q1~Q5, `prior-2025-1010/`
- 이 문서의 권고는 모두 **제안**이다. 확정은 Muse의 G0 통합에서 한다.

수치 표기 규칙

| 표시 | 뜻 |
|---|---|
| [관측] | 이 레포의 CSV에서 부록 A 스크립트로 직접 계산한 값. 파일 경로를 함께 적는다. |
| [문서] | `prior-2025-1010/*.md` 본문에만 있고 CSV에는 없는 값. 원자료로 재계산하지 못했다. |
| [웹] | 2026-12-14에 해당 URL을 읽어 확인한 내용. §7에 기록. |
| [추정] | 내 배경지식이나 산술 추정. 오늘 확인하지 못했다. |

검산 범위의 한계를 먼저 밝힌다. 레포에는 Xatu Parquet·Blockscout 캐시가 없고 홈서버에 DuckDB가 없어 `reproduce.py`·`deepen.py`를 다시 돌리지 못했다. 따라서 §1의 "재현"은 **CSV 내부 정합성과 산술의 재현**이다. 원자료에서 CSV를 다시 만드는 검증은 Astra 파이프라인(G2)의 몫으로 남는다.

---

## 0. 요약

1. **선행 수치 4개는 CSV로 재현된다.** 135.55 ETH, 411.53 ETH, 74.05%는 CSV만으로 나온다. 85.08%는 산술로 재현되지만 분모의 우선순위 수수료 0.092013 ETH가 문서 본문에만 있어 "부분 재현"이다. 두 비율의 분모는 초안 서술과 일치한다(§1).
2. **초안 §1의 "같은 빌더 공개키로 채택된 두 블록"은 재현 불가다.** `prior-2025-1010/`의 어느 CSV에도 블록 23,549,963의 빌더 공개키가 없다. 다시 계산하거나 문장을 빼야 한다(§1 11번).
3. **초안의 출발 질문("청산 31건으로 같은데 왜 입찰가가 3배인가")은 지표 선택이 만든 면이 크다.** 청산 거래 *건수*는 청산 규모의 약한 대리 변수다. 10월 10일 100블록에서 건수 5건 이상인 블록만 보면 입찰가와의 순위상관이 0.195다 [관측]. 411.53 ETH 블록은 직접 입금의 41.23%가 거래 1건에서 나왔다 [관측]. 짝짓기는 추론 도구가 아니라 사전 지정한 해부 사례 1쌍으로만 쓰기를 권고한다(§2 Q5).
4. **제안자 지급 비율(D4)은 정의는 타당하지만 해석 위협이 크다.** 411.53 ETH 블록에서 직접 입금 43건이 전부 같은 실행 컨트랙트에서 나왔다 [관측]. 이 컨트랙트가 빌더와 같은 주체라면 "수취액"은 내부 이체이고 비율은 회계상의 선택이다. 또 같은 공개키의 입찰이 채택 입찰 뒤 943ms 동안 53.13 ETH 더 올랐다 [관측]. 지급 비율은 경쟁뿐 아니라 제안자의 헤더 요청 시각에도 좌우된다(§3).
5. **경쟁 지표 중 "선두 교체 횟수"는 정의에 따라 같은 슬롯에서 14~73회로 달라진다** [관측]. 공개키 수와 1·2위 격차를 주 지표로 하고 선두 교체는 보조로 내리기를 권고한다(§2 Q3).
6. **Data Always와의 차별점은 성립하지만 초안 서술보다 좁다.** 청산·거래별 지급·제안자 지급 비율은 그 글에 없다 [웹]. 그러나 사건 선정 변수(ETH/USDT)는 그 글 저자가 스스로 한계로 꼽은 것과 같고, 경쟁과 빌더 몫의 관계는 초안이 인용하지 않은 Yang·Nayak·Zhang(arXiv 2405.01329)이 이미 다뤘다 [웹]. 포지셔닝 대안은 §4.
7. **Xatu `canonical_execution_*`(거래·트레이스·로그)가 블록 26,610,000까지 공개돼 있다** [웹]. 선행 작업을 막았던 Blockscout 호출 제한을 피할 수 있다. Astra의 실측 확인이 필요하다(§2 Q4).

### seo·Muse 결정이 필요한 선택 (결론 방향을 바꿀 수 있어 임의로 정하지 않음)

| # | 선택지 | 함의 |
|---|---|---|
| E1 | 지급 비율의 대표값: (a) 구간 합계 비율 Σ지급÷Σ수취, (b) 블록별 비율의 중앙값 | (a)는 고가치 블록 몇 개가 지배하고 (b)는 저가치 블록의 잡음이 지배한다. 급락기와 평시의 대소 관계가 둘 사이에서 뒤집힐 수 있다. 둘 다 보고하되 어느 쪽을 본문 수치로 쓸지 G1 전에 고정해야 한다. 권고는 (a) 본문, (b) 병기. |
| E2 | 분모를 총수취로 둘지(D4 현행), 환급을 뺀 순수취로 둘지 | 수수료 수취 주소가 받은 뒤 일부를 되돌려 주는 구조(주문 흐름 환급, OEV 회수)가 2026년에 늘었다면 [추정] 총수취 기준 비율은 구조적으로 낮게 나온다. 10월 10일 블록은 환급이 0이라 [문서: `deepen.py`의 assert] 두 정의가 같았다. 권고는 D4 유지, 순수취 병기, 차이가 크면 재논의. |
| E3 | "청산 관련 거래" 범위: 좁은 정의(선행과 동일: Aave V3 Core + Compound III USDC·USDT) vs 넓은 정의(Q1의 프로토콜 목록) | 31건·524건은 좁은 정의에서만 성립한다. 넓은 정의를 본문에 쓰면 10월 10일 수치도 다시 계산해야 한다. 권고는 넓은 정의 본문, 좁은 정의 병기. |
| E4 | 경쟁 지표의 평가 시점: (a) 채택 입찰의 릴레이 기록 시각, (b) 슬롯 시작 시각 고정 | (a)는 제안자 요청 시각이 늦을수록 입찰이 더 쌓여 경쟁이 심해 보인다. (b)는 늦게 요청한 슬롯의 막판 경쟁을 놓친다. 권고는 (a) 본문, (b) 병기. |
| E5 | 지급 거래가 없는 블록(수수료 수취 주소가 곧 제안자 주소)을 비율 100%로 넣을지 제외할지 | 넣으면 평균 비율이 올라간다. 권고는 별도 분류로 건수만 보고하고 비율 집계에서는 제외. |
| E6 | D1로 뽑힌 사건에 청산이 거의 없을 때의 처리 | 입찰을 보기 전에 (a) 그대로 진행하고 "청산 없는 급락"으로 쓴다, (b) 가격 기준만으로 정한 차순위 사건으로 간다 중 하나를 고정해야 한다. 사후에 고르면 D1의 취지가 무너진다. 권고는 (a). |
| E7 | 초안 §1 "같은 빌더 공개키" 문장 | 재계산해 확인하거나 삭제. Xatu `mev_relay_proposer_payload_delivered.builder_pubkey`로 확인 가능 [웹: 스키마]. |

---

## 1. 2025-10-10 선행 수치 검산

실행: 부록 A의 스크립트(`python3 … prior-2025-1010`). 입력 CSV의 sha256은 부록 B.

| # | 초안·선행 문서의 주장 | 재계산 값 | 근거 파일 | 판정 |
|---|---|---|---|---|
| 1 | 블록 23,549,963 채택 입찰가 135.55 ETH | 135.5546622534834 | `prior-2025-1010/blocks.csv`, `cohort100.csv` | 재현 |
| 2 | 블록 23,549,975 채택 입찰가 411.53 ETH | 411.5314384956931. Flashbots 기록의 canonical 행(+916ms)과 같은 값 | `blocks.csv`, `cohort100.csv`, `flashbots-12775605.csv` | 재현 |
| 3 | 슬롯 시작 21:18:59 / 21:21:23, 간격 2분 24초, 약 3배 | 144초, 3.0359배 | `blocks.csv` | 재현 |
| 4 | 청산 관련 거래 각 31건 | 31 / 31. 100블록 중 공동 최다 | `cohort100.csv` (`liquidation_tx`) | 재현. 정의는 아래 주 1 |
| 5 | LINK 관련 거래 6건 / 11건 | 6 / 11 | `cohort100.csv` (`link_tx`) | 재현 |
| 6 | 직접 입금 483.59 ETH (43건) | 483.589387778364301828 (43건) | `payments72.csv` | 재현 |
| 7 | 그중 LINK 11건 358.08 ETH = **74.05%** | 358.082507047909973178, 74.0468% | `payments72.csv` | 재현. 분모는 직접 입금액이며 초안 서술과 일치 |
| 8 | 청산 이벤트 동반 31건 444.88 ETH = 92.00% | 444.880778523850819343, 91.9956% | `payments72.csv` | 재현 |
| 9 | 제안자 지급 비율 **85.08%** | 411.531438495693134164 ÷ (483.589387778364301828 + 0.092013) = 85.0832% | 분자: `blocks.csv`(부동소수, 문서의 wei 값과 차이 3.4e-14). 분모의 직접 입금: `payments72.csv`. 우선순위 수수료 0.092013: [문서] `선행글과-LINK-청산.md` 표 | **부분 재현.** 분모 정의는 초안 §2와 일치. 우선순위 수수료를 빼도 85.0994%라 결론은 같다 |
| 10 | 순유입 약 72.147234 ETH | 72.147234282671167664 | 위와 같음 + 지급 가스비 0.002728 [문서] | 부분 재현(산술) |
| 11 | "같은 빌더 공개키로 채택된 두 블록" (초안 §1) | 계산 불가 | `blocks.csv` 열은 utc·unix·slot·block·hash·bid_eth·positive_distinct_values뿐. `flashbots-12775605.csv`는 슬롯 12,775,605만 포함 | **재현 불가** |
| 12 | Flashbots 입찰 220건, 공개키 12개, 누적 최고가 333.98(≤0ms)·411.53(916ms)·423.21(966ms) | 220행, 12개, 333.98 / 411.53 / 423.21 | `flashbots-12775605.csv` | 재현 |
| 13 | 100블록에서 청산 524건, LINK 123건·45블록, 최다 11·차순위 8, 입찰가 상위 10개 중 8개에 LINK | 524 / 123 / 45 / 11·8 / 8 | `cohort100.csv` | 재현 |
| 14 | 입찰가 확인 84/100·92/100·82/100, 중앙값 0.01409·15.47454·0.01260, 경계별 중앙값 11.54→21.27, 17.29→13.65 | 모두 일치. `windows.csv` 14행 전부 `blocks.csv`에서 재계산됨 | `blocks.csv`, `windows.csv` | 재현 |
| 15 | 21:10 시가→21:19 종가 BTC −9.14%, ETH −10.22%. 일중 저가 102,000 / 3,435, 21:20 봉 | −9.14% / −10.22%, 102000.00 / 3435.00 @21:20 | `prices.csv` | 재현 |
| 16 | 1초봉 저점 BTC 21:20:11, ETH 21:20:25, LINK 21:21:32. LINK 19.61→7.90, −59.7% | 일치 | `prices1s.csv` | 재현 |
| 17 | 내부 호출 223개, 세 릴레이(Agnostic Gnosis·Flashbots·Ultra Sound)의 값 일치 | 계산 불가 | CSV에 내부 호출·릴레이명 없음 | **재현 불가** [문서] |

주 1. `liquidation_tx`의 정의는 `prior-2025-1010/deepen.py`의 `strict` 집합이다. Aave V3 Ethereum Core 풀의 LiquidationCall 또는 Compound III USDC·USDT 시장의 AbsorbDebt가 있는 거래를 해시로 중복 제거한 것이다. BuyCollateral만 있는 거래는 세지 않는다.

초안에 없지만 검산 중 확인한 사실

- **채택 입찰은 그 릴레이 기록의 최고가가 아니다.** 채택 입찰 시각(+916ms) 뒤로 27건이 더 기록됐고 그중 26건이 411.53 ETH보다 높다. 최고는 +1859ms의 464.67 ETH이고 채택 블록과 **같은 공개키**다. 선행 문서는 +966ms의 423.21 ETH(다른 공개키)만 언급한다. [관측: `flashbots-12775605.csv`]
- **74.05%는 거래 1건에 크게 기댄다.** 최대 입금 거래 1건이 직접 입금의 41.23%, 상위 2건이 60.30%다. 최대 거래를 빼면 LINK 비중은 55.84%다. [관측: `payments72.csv`]
- **직접 입금 43건의 진입 컨트랙트는 모두 `0xaD213Ae0…3221` 하나다.** [관측: `payments72.csv`]
- **이벤트 태그가 하나도 없는 입금 거래가 9건, 34.89 ETH(7.21%)다.** BuyCollateral만 있는 3건은 3.82 ETH(0.79%)다. [관측: `payments72.csv`]
- **릴레이 값 확인 비율이 사건일과 비교일에서 다르다.** 20분 구간에서 92/100 대 84/100·82/100, 하루 전체에서 86.14% 대 80.95%·80.88%다. [관측: `blocks.csv`]
- 초안 50·61행의 상대 링크(`1010-블록경매/…`)는 이 레포에서 깨진다. 실제 경로는 `prior-2025-1010/`다.

---

## 2. Q1~Q5 권고 정의

### Q1. "청산 관련 거래"의 조작적 정의

**권고.** 거래 해시 단위로, 허용 목록에 있는 컨트랙트 주소가 낸 이벤트로만 태그한다. 태그는 세 층으로 나눈다.

| 층 | 뜻 | 이벤트 (프로토콜) |
|---|---|---|
| L1 청산 실행 | 차주의 포지션이 실제로 청산된 거래 | Aave V3 풀 `LiquidationCall`(Core와 그 밖의 메인넷 시장, 같은 이벤트를 쓰는 포크 포함), Compound III Comet `AbsorbDebt`, Morpho Blue `Liquidate`, Euler v2 볼트 `Liquidate`, Maker/Sky `Bark` |
| L2 청산 담보 매입 | 프로토콜이 보유한 청산 담보를 사는 거래 | Compound III `BuyCollateral`, Maker/Sky 경매 `Take` |
| A 자산 태그 | L1·L2 이벤트의 담보 자산 | 이벤트의 담보 토픽·필드 |

- 본문의 "청산 관련 거래"는 **L1이 하나 이상 있는 거래**로 한다. L2만 있는 거래는 따로 센다.
- 선행과 같은 **좁은 정의**(Aave V3 Core + Comet USDC·USDT의 L1)를 항상 함께 계산한다. 10월 10일 수치(31건, 524건)와 직접 비교하는 표는 좁은 정의로만 만든다.
- 이벤트 서명과 topic0, 컨트랙트 주소 목록은 Astra가 각 프로토콜의 공식 배포 목록과 ABI에서 뽑아 파일로 동결한다. 위 표에서 Aave·Compound 세 이벤트의 topic0는 `prior-2025-1010/deepen.py`에 있다. **Morpho·Euler·Maker의 이벤트명은 [추정]이며 ABI로 확인해야 한다.**

**지급액 분리.** 분리하지 않는다. 지급액은 "L1 이벤트를 포함한 거래가 수수료 수취 주소에 보낸 ETH"로만 부른다. 청산 거래는 한 거래 안에서 부채 상환, 담보 수령, DEX 매도, 빌더 지급을 함께 하고 지급은 그 순이익에서 나온다. 청산 몫과 스왑 몫을 가르려면 반사실 가격이 필요하다. 계산할 수 있는 것은 두 가지뿐이다.

- 오라클 가격 기준 청산 보너스(수령 담보 가치 − 상환 부채 가치). 이벤트 금액과 해당 블록의 오라클 가격으로 계산한다. 급락 중에는 오라클이 시장가보다 늦으므로 실현 이익의 상한 성격이다.
- 초안 §4의 "대표 청산 사례"에 한해 이 값을 제시하고, 전 블록 집계에는 쓰지 않는다.

**토큰 지급.** 분모(D4)는 ETH만 센다. 수수료 수취 주소로 들어온 ERC-20(WETH 포함) Transfer는 건수와 수량만 진단 열로 남기고 ETH로 환산해 더하지 않는다. 0이 아니면 한계로 적는다.

**근거.** (1) 이벤트 기반 태그는 재현 가능하고 주소 허용 목록이 포크·사칭 컨트랙트의 같은 서명 이벤트를 걸러 낸다. 선행 코드도 주소를 확인한다(`deepen.py`). (2) L1과 L2를 나눠야 하는 이유는 10월 10일 블록에 있다. BuyCollateral만 있는 거래 3건이 존재하고, 선행 문서도 Compound의 재고 매입이 개별 차주와 일대일 대응하지 않는다고 적었다. (3) 건수 31 → 34, 비중 92.00% → 92.79%로 이 블록에서는 차이가 작다 [관측: `payments72.csv`]. 다른 사건에서도 작다는 보장은 없다.

**대안과 비용.**

| 대안 | 비용 |
|---|---|
| 좁은 정의만 사용 | 2026년 사건에서 Morpho·Euler 등의 청산을 놓친다. 놓친 만큼 "청산과 무관한 지급"이 부풀려진다. |
| 호출 대상·함수 선택자 기반 | 청산 봇은 자체 컨트랙트를 거치므로 선택자로는 잡히지 않는다. 내부 호출 추적이 필요하고 이벤트보다 얻는 것이 없다. |
| 지급액을 이벤트 금액 비율로 안분 | 근거 없는 가정이 들어간다. 원고에서 "청산 이익"이라는 표현을 쓰게 만드는 길이라 권하지 않는다. |
| 오라클 갱신 거래까지 "청산 관련"에 포함 | 같은 블록의 갱신 거래가 청산을 가능하게 한 경우를 잡을 수 있지만 인과 판정이 필요하다. 대표 사례 해부에서만 본다. |

**확인이 필요한 구조 변화 [추정].** 2025년 이후 일부 대출 프로토콜은 오라클 갱신에 따르는 청산 기회를 별도 경매로 회수(OEV)한다. 이 경로에서는 청산자의 지급 일부가 빌더를 거쳐 프로토콜·오라클 측으로 환급되거나 아예 빌더를 거치지 않을 수 있다. 사실이라면 2026년 사건의 수수료 수취 주소 입금액과 환급액이 2025년과 구조적으로 다르다. G2에서 수수료 수취 주소의 **유출**을 범주별로 집계해 확인해야 한다(E2와 연결).

### Q2. 우선순위 수수료와 제안자 지급의 계산식

**권고.** 정규 블록 b마다 다음을 계산한다.

| 기호 | 정의 |
|---|---|
| FR(b) | 실행 페이로드의 fee_recipient (`canonical_beacon_block.execution_payload_fee_recipient`) |
| P(b) | Σ 거래별 gas_used × (실효 가스 가격 − base_fee_per_gas). 블록의 모든 거래 포함 |
| Dep(b) | FR(b)로 들어온 성공한 ETH 이체의 합. 최상위 거래(to = FR)와 내부 호출을 모두 포함하고, 되돌려진 호출과 보낸 쪽이 FR인 이체는 제외 |
| Pay(b) | 제안자 측 실제 지급액. 릴레이 전달 기록의 `value`(정규 블록 해시와 일치, 양수 값이 1종)이면서 온체인에서 FR 또는 그 중간 컨트랙트가 `proposer_fee_recipient`로 보낸 ETH와 **wei 단위로 일치**하는 값 |
| Ref(b) | FR(b)에서 나간 ETH 중 Pay가 아닌 것(환급 등). 범주별 집계 |
| R(b) | Pay(b) ÷ (Dep(b) + P(b)). D4 그대로 |

- **base fee와 blob 수수료는 분자·분모 어디에도 넣지 않는다.** 둘 다 소각되어 FR로 가지 않는다.
- **실효 가스 가격**은 영수증 값을 쓴다. Xatu `canonical_execution_transaction.gas_price`가 실효 가격인지는 스키마 문서만으로 알 수 없다 [웹]. 회귀 시험으로 확인한다: 블록 23,549,975의 P는 0.092013 ETH여야 한다 [문서].
- **지급 거래 자신의 우선순위 수수료**는 빌더가 자기에게 내는 돈이지만 그대로 포함한다(선행 계산 및 Blockscout 블록 값과 같은 방식). 10월 10일 블록에서 지급 거래의 가스비 전체가 0.002728 ETH [문서]라 영향은 분모의 0.001% 미만이다.
- **잔액 차이(balance diff)로 계산하지 않는다.** 합의 계층 출금과 우선순위 수수료 적립이 섞인다. 호출 트레이스의 값 이체로 계산한다.
- **지급 거래 식별.** "마지막 거래"라고 가정하지 않는다. 규칙은 "블록 안에서 FR(또는 FR이 호출한 중간 컨트랙트)에서 릴레이 기록의 `proposer_fee_recipient`로 간 성공한 이체"다. 10월 10일 블록은 중간 컨트랙트 `0x167E…Ac0a`를 거쳤다 [관측: `payments72.csv` 71번 행, 문서].

블록 분류 (비율 집계는 C1만)

| 분류 | 조건 | 처리 |
|---|---|---|
| C1 | 릴레이 전달 기록과 해시 일치, FR ≠ proposer_fee_recipient, 온체인 지급이 `value`와 일치 | R(b) 계산. 본문 수치 |
| C2 | 릴레이 일치, FR = proposer_fee_recipient (지급 거래 없음) | 건수와 블록 가치만 보고. 비율은 정의상 100%라 집계에서 제외 (E5) |
| C3 | 릴레이 일치, 온체인 지급이 `value`와 불일치 | 건수와 차액 보고. 집계 제외 |
| C4 | 릴레이 기록 없음 | 블록 가치(Dep + P)만 보고. "자체 빌드"라고 부르지 않는다 |

**자체 빌드 판정.** 판정하지 않는다. 릴레이 기록이 없는 블록은 자체 빌드일 수도, 수집되지 않은 릴레이를 거쳤을 수도, 기록이 누락됐을 수도 있다. 원고에서는 "릴레이 전달 기록이 확인되지 않은 블록"이라고만 쓴다. 10월 10일 20분 구간에서 8/100, 비교일은 16/100·18/100이다 [관측: `blocks.csv`].

**모든 정규 블록에 정의되는 보조 지표.** 블록 가치 V(b) = Dep(b) + P(b). 릴레이 관측 여부와 무관하게 100% 계산된다. 사건일과 비교일의 릴레이 확인 비율이 다르므로(§1), 구간 비교의 주 지표는 채택 입찰가가 아니라 V(b)로 두기를 권고한다.

**대안과 비용.**

| 대안 | 비용 |
|---|---|
| 분모를 순수취(Dep + P − Ref)로 | Yang 외 논문의 빌더 이익 정의와 맞는다 [웹]. D4를 바꿔야 한다. 환급이 같은 블록 안에서 일어난 것만 잡힌다. (E2) |
| Pay를 릴레이 `value`만으로 | 구현이 쉽다. 온체인과 다를 때 알 수 없고 "실제 지급액"이라는 D4 문구와 어긋난다. |
| Pay를 온체인만으로(릴레이 없이) | C4까지 포괄하려면 지급 거래를 휴리스틱으로 찾아야 해서 오분류가 생긴다. |
| R(b)를 0~100%로 절단 | 보조금(R > 100%) 블록의 정보가 사라진다. 절단하지 않고 분포로 보고한다. |

### Q3. 입찰 경쟁 지표

**권고.** 슬롯 s, 릴레이 r마다 `mev_relay_bid_trace`에서 `parent_hash`가 정규 블록의 부모 해시와 같은 기록만 중복 제거해 쓴다. 시각은 `timestamp_ms` − 슬롯 시작(ms)이다. `event_date_time`은 수집 시각이라 쓰지 않는다 [문서: `사례분석.md`, 웹: 스키마].

| 지표 | 정의 | 지위 |
|---|---|---|
| N_pk | 평가 시점 t\*까지 입찰을 1건 이상 낸 서로 다른 `builder_pubkey` 수 | 주 지표 |
| G | t\* 시점에 공개키별 최고 입찰을 구해, (1위 − 2위 공개키) ÷ 1위 | 주 지표 |
| LC | [t\* − 2000ms, t\*] 구간에서 선두 공개키가 바뀐 횟수 | 보조. 두 가지 의미론(아래)으로 모두 보고 |
| t\* | 그 릴레이 기록에서 정규 블록 해시를 가진 입찰의 시각 | 정규 해시가 그 릴레이에 없으면 그 슬롯은 해당 릴레이에서 결측 |

- **같은 릴레이 안에서만 비교한다.** 릴레이마다 공개 범위와 시각 기록 기준이 다를 수 있고 [추정], Xatu 문서는 수집 방식을 "여러 릴레이에서 여러 인스턴스가 스크레이핑"이라고만 밝힌다 [웹]. 릴레이 간 밀리초 비교와 릴레이를 합친 입찰 수는 보고하지 않는다.
- **주 릴레이는 사전 규칙으로 고른다.** 비교군 4주 구간에서 "정규 블록 해시가 입찰 기록에 나타난 슬롯 비율"이 가장 높은 릴레이. 입찰가가 아니라 관측 범위로 고르며, 사건 구간의 입찰을 보기 전에 고정한다. 나머지 릴레이는 부록 표로 낸다.
- **공개키는 빌더가 아니다.** N_pk는 "공개키 수"라고만 쓴다. 공개 라벨 목록으로 묶은 "라벨 기준 주체 수"는 출처를 밝혀 보조로 낸다. 1·2위 공개키가 같은 주체면 G는 경쟁을 뜻하지 않으므로, 라벨이 같은 경우를 표시한다.

**근거: 10월 10일 슬롯 12,775,605의 Flashbots 기록으로 본 정의 민감도** [관측: `flashbots-12775605.csv`]

| 구간 | 입찰 수 | 공개키 수 | 선두 교체(공개키별 최고가 유지) | 선두 교체(공개키별 최신가) | 1·2위 격차 |
|---|---:|---:|---:|---:|---:|
| 전체 기록 | 220 | 12 | 54 | 73 | 6.41 ETH (1.38%) |
| ≤ 0ms | 149 | 12 | 38 | 50 | 7.44 ETH (2.23%) |
| ≤ 916ms (채택 입찰 시각) | 193 | 12 | 47 | 62 | 2.93 ETH (0.71%) |
| −3000 ~ +2000ms | 136 | 12 | 39 | 48 | 6.41 ETH (1.38%) |
| −2000 ~ 0ms | 38 | 10 | 14 | 16 | 7.44 ETH (2.23%) |

- 선두 교체 횟수는 구간과 의미론에 따라 14~73회다. 공개키 수(10~12)와 격차(0.71~2.23%)는 훨씬 안정적이다. 이것이 LC를 보조로 내리는 이유다.
- 같은 공개키 안에서 직전보다 낮은 입찰이 30번 나온다. 입찰은 단조 증가가 아니므로 "누적 최고가"는 그 시점의 유효 최고가와 다를 수 있다. 취소·교체 여부는 공개 기록에 없다 [문서: `사례분석.md`].
- 공개키별 입찰 수는 56, 45, 24, 17, 16, 16, 14, 13, 8, 5, 4, 2건이다. 상위 2개 공개키가 220건 중 101건이다. 입찰 *수*는 경쟁 지표로 쓰지 않는다.

**대안과 비용.**

| 대안 | 비용 |
|---|---|
| t\*를 슬롯 시작(0ms)으로 고정 | 모든 슬롯·릴레이에서 정의되고 제안자 행동과 무관하다. 늦게 요청한 슬롯의 막판 경쟁을 놓친다. 이 슬롯에서 0ms 이후 916ms까지 44건이 더 들어왔다 [관측]. (E4) |
| 전체 릴레이 합산 | 표본이 늘지만 같은 입찰이 여러 릴레이에 중복되고 시각 기준이 섞인다. |
| 진짜 가치 기반 경쟁 지수(Yang 외) | 개념적으로 가장 낫다. 블록 내용이 담긴 전체 입찰 자료가 필요하고 공개 자료로는 불가능하다 [웹]. |

**해석상 주의(식별 위협과 연결).** G와 R(b)는 채택 입찰가를 공유한다. 분자(지급)와 1위 입찰이 같은 값이므로 둘 사이의 상관에는 기계적 성분이 있다. "경쟁이 심하면 지급 비율이 높다"는 문장은 이 성분을 떼어 낸 뒤에만 쓸 수 있고, 사건 1건·약 100블록으로는 떼어 낼 수 없다고 본다(§3 T10).

### Q4. Xatu 테이블, 조인 키, 정규 블록, 결측 슬롯

스키마 사실은 [웹](§7). 실제 파일의 열·행 수·중복은 Astra가 실측으로 확인해야 한다.

**권고 테이블.**

| 용도 | 테이블 | 핵심 열 | 공개 범위 (문서 기재) |
|---|---|---|---|
| 정규 블록 | `canonical_beacon_block` | slot, slot_start_date_time, block_root, proposer_index, execution_payload_block_hash / _block_number / _parent_hash / _fee_recipient / _base_fee_per_gas | 메인넷 2020-12-01 ~ 2026-12-12 |
| 채택 입찰·제안자 주소 | `mev_relay_proposer_payload_delivered` | slot, relay_name, block_hash, builder_pubkey, proposer_pubkey, proposer_fee_recipient, value | 메인넷 2020-12-01 ~ 2026-12-11 |
| 입찰 기록 | `mev_relay_bid_trace` | slot, relay_name, parent_hash, block_hash, builder_pubkey, value, timestamp_ms, optimistic_submission | 메인넷 2024-09-13 ~ 2026-12-11 |
| 거래·내부 이체·이벤트 | `canonical_execution_transaction` / `_traces` / `_logs` | block_number, transaction_hash, gas_used, gas_price / action_from, action_to, action_value, error / address, topic0~3, data | 블록 번호 1000개 단위, 메인넷 0 ~ 26,610,000 |

- **조인 키.** 정규 블록 ↔ 전달 기록은 (slot, execution_payload_block_hash = block_hash). 정규 블록 ↔ 입찰 기록은 (slot, execution_payload_parent_hash = parent_hash)로 같은 부모 위의 후보만 남기고, 채택 여부는 block_hash 일치로 판정한다. 선행 `reproduce.py`와 같은 방식이다. 합의 계층 ↔ 실행 계층은 execution_payload_block_number = block_number로 잇고 해시를 대조한다.
- **`value` 해석.** 선행 코드는 Parquet의 UInt256을 리틀엔디언 바이트로 읽었다(`reproduce.py`의 `eth()`). 회귀 시험: 슬롯 12,775,605의 전달 값은 411.531438495693134164 ETH여야 한다 [문서].
- **중복.** 문서는 ClickHouse 조회 시 `FINAL`을 쓰라고 하고, 여러 인스턴스가 수집한다고 적는다. Parquet에는 중복 행이 있다고 가정하고 명시적 키로 중복을 제거한다. 전달 기록은 (relay_name, slot, block_hash, value), 입찰 기록은 (relay_name, slot, parent_hash, block_hash, builder_pubkey, value, timestamp_ms).
- **정규 블록 판정.** `canonical_beacon_block`에 행이 있는 슬롯. 문서는 "확정된 비콘 체인에서 유도"라고 정의한다. 수집 시점에 사건 구간이 확정(약 13분 이후)됐는지 확인한다.
- **결측 슬롯.** 문서는 빈 슬롯의 표현 방식을 밝히지 않는다. 선행 자료에서는 행이 없는 것으로 나타난다: 하루 7,200슬롯 중 36·52·45개가 빠진다 [관측: `blocks.csv`]. 처리 규칙: 구간의 슬롯 목록을 genesis 시각에서 직접 만들고, 행이 없는 슬롯은 "빈 슬롯"으로 표에 남기며 블록 단위 통계에서는 제외한다. 빈 슬롯 수를 구간마다 보고한다. 빈 슬롯의 입찰 기록은 분석하지 않는다.
- **실행 계층 자료의 시간 범위 [추정].** 26,610,000번 블록은 23,549,975번(2025-10-10 21:21 UTC) 뒤 3,060,025블록이다. 12초 간격이면 425.0일 뒤인 2026-12-09 무렵이고, 빈 슬롯을 0.5~0.7%로 보면 12-11~12-12다. 사건이 12월 둘째 주에 걸리면 자료가 아직 없을 수 있다. 이 경우 사건을 바꾸지 말고 기다린다(§5).

**근거.** 선행 작업은 "다른 고가치 블록 9개의 내부 지급액 비교를 Blockscout 호출 제한으로 마치지 못했다"(초안 §4). 전후 60분은 약 600블록, 비교군 4주와 2025-10-10을 합쳐도 1000블록 묶음 파일 10개 안팎이다. Xatu 트레이스·로그를 주 자료로 쓰고 Blockscout는 표본 블록의 교차 검증에만 쓰면 호출 제한 문제가 사라진다.

**대안과 비용.**

| 대안 | 비용 |
|---|---|
| Blockscout만 사용(선행 방식) | 호출 제한. 600블록 × 5구간 이상은 비현실적이다. |
| 자체 아카이브 노드·유료 RPC의 트레이스 | 가장 확실하다. 비용이 들고 brief의 "공개 데이터만" 제약에 걸린다. |
| 릴레이 데이터 API 직접 조회 | 과거 슬롯은 빈 응답일 수 있다. 선행 작업에서 Flashbots API가 해당 슬롯에 빈 배열을 돌려줬다 [문서: `사례분석.md`]. |

### Q5. 짝짓기 기준과 표본 크기 하한

**권고.** 짝짓기를 통계적 비교 도구로 쓰지 않는다. 역할을 둘로 나눈다.

1. **해부 사례 1쌍(그림 2 "두 블록의 해부").** 선정 규칙을 G1 전에 고정한다.
   - A = 집중 구간(기준점 ±10분)의 C1 블록 중 채택 입찰가가 가장 높은 블록.
   - B = A를 뺀 C1 블록 중 L1 청산 거래 수가 A와 가장 가까운 블록. 동률이면 블록 번호가 A에 가장 가까운 것.
   - 건수 차이가 max(2건, A의 10%)를 넘으면 "비교할 블록 없음"으로 보고하고 A만 해부한다.
   - 이 규칙을 10월 10일 100블록에 적용하면 A = 23,549,975, B = 23,549,963(차이 0건)으로 초안의 두 블록이 그대로 나온다. 다음 후보는 23,549,965(19건)다 [관측: `cohort100.csv`].
2. **전 블록 기술 통계.** 집중 구간의 모든 C1 블록으로 입찰가(또는 V)와 청산 지표의 순위상관을 보고한다. L1 거래가 1건 이상인 C1 블록이 30개 미만이면 계수를 내지 않고 건수 표만 낸다. 30은 관례적 하한이며 근거 있는 검정력 계산이 아니다. 10월 10일에는 74개였다 [관측].

**매칭 변수.** 1차는 L1 거래 건수(단순하고 선행과 호환), 2차는 L1 이벤트의 상환 부채 합계(기준 통화 환산)다. 2차는 가격 환산 규칙이 늘어나므로 보조로만 쓴다.

**근거.** 건수는 약한 매칭 변수다 [관측: `cohort100.csv`, 입찰가 확인 92블록].

| 부분집합 | 블록 수 | 입찰가–청산 건수 순위상관 |
|---|---:|---:|
| 전체 | 92 | 0.625 |
| 청산 1건 이상 | 74 | 0.437 |
| 5건 이상 | 40 | 0.195 |
| 10건 이상 | 20 | 0.309 |
| 15건 이상 | 10 | 0.840 |

- 전체 0.625에는 "급락 전 조용한 블록"과 "급락 중 블록"의 차이가 들어 있다. 청산이 많은 블록끼리는 건수가 입찰가를 거의 설명하지 못한다.
- 그러므로 건수를 맞춘 두 블록의 입찰가가 다른 것은 놀라운 일이 아니라 예상되는 일이다. 원고는 "건수가 같아도 달랐다"를 수수께끼로 세우기보다, 건수가 규모를 대변하지 못한다는 점을 해부로 보여 주는 편이 정확하다.
- A는 결과 변수(입찰가)로 고르므로 이 쌍에서 원인을 추론할 수 없다. 원고에서는 "가장 비싼 블록이 무엇으로 이뤄졌나"의 기술로만 쓴다.

**대안과 비용.**

| 대안 | 비용 |
|---|---|
| 상위 k개 블록을 각각 짝지어 평균 차이 검정 | 블록 100개, 시간상 인접해 서로 독립이 아니다. 검정 결과를 믿을 수 없다. |
| 사후에 "설명이 잘 되는" 쌍 선택 | 선택 편향. D1의 취지와 충돌한다. |
| 짝짓기 생략, A만 해부 | 가장 안전하다. 초안 §5의 2번 구성("두 블록")을 바꿔야 한다. |

### Q6에 대한 한 줄

부록 A의 검산은 홈서버 기본 Python 3.9.6 표준 라이브러리만으로 돌았다. 환경 선택은 Astra의 제안을 따른다.

---

## 3. 식별 위협

| # | 위협 | 이 레포 자료에서 본 근거 | 완화 | 원고에서 주장 가능한 범위 |
|---|---|---|---|---|
| T1 | **선택 편향** | 2025-10-10의 두 블록과 411.53 ETH 블록은 입찰가를 보고 골랐다 [문서: `선행글과-LINK-청산.md`]. 새 사건의 D1은 입찰과 무관하지만, 90일 중 최악의 10분이라는 점에서 극단값이다 | D1 세부를 G1 전에 파일로 고정(§5). 청산이 없을 때의 처리(E6)도 사전 고정. 2025-10-10은 "입찰을 보고 고른 사례"라고 명시 | "가격 기준으로 미리 정한 한 사건에서 이렇게 관측됐다." 급락 일반에 대한 주장은 불가 |
| T2 | **릴레이 관측 범위** | 입찰가 확인 비율이 사건일 92/100, 비교일 84/100·82/100로 다르다. 하루 전체도 86.14% 대 약 80.9% [관측: `blocks.csv`]. 미관측이 무작위라는 보장이 없다 [문서] | 구간 비교의 주 지표를 모든 블록에 정의되는 V(b)로. 릴레이 지표는 릴레이별 관측 비율과 함께 제시 | "관측된 릴레이 기록이 있는 블록 n/N개에서"를 항상 붙인다. 경매 전체라고 쓰지 않는다 |
| T3 | **빌더 공개키 ≠ 빌더 정체성** | 슬롯 12,775,605의 12개 공개키가 몇 개 주체인지 파일로 알 수 없다. 채택 뒤 더 높은 입찰을 낸 공개키 셋 중 하나는 채택 공개키 자신이다 [관측] | N_pk는 "공개키 수"로 표기. 라벨 기준 주체 수는 출처와 함께 보조 | "서로 다른 공개키 n개." "빌더 n곳"은 라벨 출처를 밝힌 경우에만 |
| T4 | **수수료 수취 주소 ≠ 제안자** | 10월 10일 블록은 FR이 받은 뒤 마지막 거래로 중간 컨트랙트를 거쳐 제안자 측에 보냈다 [관측·문서]. FR이 곧 제안자 주소인 블록 유형도 있다 | 블록 분류 C1~C4(Q2). 지급은 릴레이 값과 온체인 이체의 wei 일치로 확인 | "수수료 수취 주소에서 관측한 ETH 흐름 기준." 비율은 C1 블록에 한정 |
| T5 | **자체 빌드** | 릴레이 기록 없는 블록이 20분 구간에 8~18개 [관측]. 자체 빌드인지 미수집 릴레이인지 구분할 자료가 없다 | 판정하지 않고 C4로 분류. V(b)만 보고 | "릴레이 전달 기록이 확인되지 않은 블록." 자체 빌드 비율은 주장 불가 |
| T6 | **장외 정산** | 순유입 72.147 ETH는 한 주소의 한 블록 흐름이다 [문서·산술 재현]. 직접 입금 43건이 전부 한 컨트랙트에서 나왔다 [관측]. 그 컨트랙트와 빌더의 관계는 파일로 알 수 없다 | 잔액을 순이익이라 부르지 않는다(D4). 진입 컨트랙트 집중도를 블록마다 보고. 환급 유출 집계(E2) | "이 주소가 이 블록에서 받은 ETH의 x%가 제안자 측으로 갔다." 빌더의 이익·마진은 주장 불가. 입금 주체가 빌더와 같을 가능성을 한계에 명시 |
| T7 | **청산 이익과 스왑 이익의 혼합** | LINK 11건은 모두 청산 이벤트를 동반한다 [관측]. 한 거래에 스왑과 청산이 공존한다는 점은 [문서]. 이벤트 태그가 없는 입금도 9건 34.89 ETH [관측] | 거래 단위로만 집계(Q1). 분리 시도 없음. 대표 사례에서만 오라클 기준 보너스 병기 | "청산 이벤트를 포함한 거래가 보낸 ETH." "청산으로 번 돈", "청산 이익"은 쓰지 않는다 |
| T8 | **동시 급락 자산의 교란** | 같은 20분에 ETH −11.9%, BTC −10.9%, LINK −59.7%(21:10 시가 대비 1초봉 저가) [관측: `prices1s.csv`]. D1은 ETH만 본다. LINK 저점(21:21:32)은 해당 슬롯 시작 9초 뒤다 | BTC와 주요 담보 자산 가격을 같은 시간축에 병기. 자산별 기여는 태그별 지급액으로만. 거래소 가격이 아니라 오라클 갱신 시점으로 순서 판정 | "ETH 급락 구간에 이 자산 담보의 청산 거래가 지급의 x%를 차지했다." 어느 자산의 하락이 원인인지는 주장 불가 |
| T9 | **제안자의 요청 시각** | 같은 공개키의 입찰이 채택 입찰(+916ms, 411.53) 뒤 943ms 동안 464.67 ETH까지 53.13 ETH 올랐다 [관측]. 채택가는 경쟁 강도뿐 아니라 요청 시각의 함수다 | t\*(채택 입찰 시각)를 블록마다 보고하고, 지급 비율과 경쟁 지표를 볼 때 함께 제시. D5에 따라 반사실 수익은 계산하지 않는다 | "채택 입찰은 슬롯 시작 뒤 x ms에 기록됐다." "더 기다렸다면"은 쓰지 않는다 |
| T10 | **기계적 상관과 표본 의존성** | R(b)의 분자와 G의 1위 입찰이 같은 값이다. 집중 구간은 약 100블록이고 시간상 이어져 있다. 경계를 1분 옮기면 전후 10분 중앙값의 대소가 뒤집힌다(11.54→21.27 대 17.29→13.65) [관측: `windows.csv`] | 블록을 독립 표본으로 보는 검정을 하지 않는다. 전후 반분 비교 대신 시계열 그림. ±1분·±5분 민감도(D2)에서 방향이 바뀌는 결과는 본문에 쓰지 않는다 | "이 사건에서 두 지표가 함께 움직였다/움직이지 않았다"는 기술까지. "경쟁이 지급 비율을 높였다"는 주장 불가 |
| T11 | **기간 간 제도 변화** | 2025-10-10과 2026년 가을 사이에 하드포크와 가스 한도 변경이 있었을 것이다 [추정]. 청산 가치 회수 경로(OEV)도 바뀌었을 수 있다 [추정]. Xatu 스키마에는 다음 포크(Gloas)용 열이 이미 있다 [웹] | 후보 구간과 비교군 4주 안에 메인넷 포크·주요 프로토콜 파라미터 변경이 없는지 G1 전에 확인. 2025-10-10과는 절대액이 아니라 구성비 위주로 비교 | "2025년 사례에서는 이랬고 2026년 사건에서는 이랬다." 차이를 시장 상황 탓으로 돌리는 주장은 불가 |
| T12 | **가격 시각 정렬** | 1분봉 기준 최악의 10분은 21:20:00에 끝나고, 1초봉 기준(21:10~21:30 자료 안에서만)은 21:20:27에 끝난다 [관측]. 차이가 슬롯 2개를 넘는다 | 기준점 산출의 봉 해상도·수익률 정의를 고정(§5). 블록은 슬롯 시작 시각으로 배정 | 가격과 블록의 선후는 초 단위까지만. 거래소 가격은 관측처이지 청산 조건이 아님을 명시 |

T1~T8은 계약이 요구한 항목이고 T9~T12는 검산 중 추가한 항목이다.

**D1 규칙을 2025-10-10에 적용해 본 결과** [관측: `prices.csv`, `cohort100.csv`]. 1분봉 종가 기준 10분 수익률의 그날 최저는 −10.216%이고 21:19 봉에서 끝난다(기준점 21:20:00). 고정 10분 구간으로 나눠도 같은 구간(21:10 시작)이 나온다. 이 기준점으로 나누면

- 입찰가 상위 10개 블록 중 8개가 기준점 **뒤**에 있다. 411.53 ETH 블록도 기준점 83초 뒤다.
- 채택 입찰가 합계는 기준점 앞 10분 1,086.17 ETH(48블록), 뒤 10분 2,316.68 ETH(44블록)다.
- 좁은 정의의 청산 거래는 앞 295건, 뒤 229건이다.

즉 이 사례에서 청산 건수는 하락 중에 더 많았고 입찰가는 저점 직후에 더 높았다. 초안의 세 번째 질문 "급락 때 입찰 경쟁이 심해졌나"는 **하락 구간과 저점 직후 구간을 나눠** 물어야 한다. D2의 대칭 구간은 이를 담을 수 있으므로 D2는 그대로 두고 질문의 문구만 고치면 된다. 다만 위 T10대로 1분 이동에 방향이 바뀌는 비교는 본문에 쓰지 않는다. 또 10월 10일의 기준점은 그날 하루 자료에서만 찾은 것이라 D1(90일 창)의 엄밀한 적용은 아니다.

---

## 4. Data Always 선행연구와의 차별점

대상: Data Always, "The Influence of CeFi-DeFi Arbitrage on MEV-Boost Auction Bid Profiles", ethresear.ch, 2023-10-31 [웹: https://ethresear.ch/t/17258, 2026-12-14 확인].

| 항목 | Data Always (2023) | 이번 연구(초안) | 차별 성립 여부 |
|---|---|---|---|
| 가격 자료 | Binance ETH/USDT 1초봉, 2023-01~09 | Binance ETH/USDT 1초봉 | **같다** |
| 변동성 표지 | 직전 12초 변동성이 높은 슬롯을 표지. 가격 변화 절댓값으로도 비슷한 결과 | 90일 중 10분 수익률 최저 구간 1건 | 변수는 같고 단위가 다르다(슬롯 다수 대 사건 1건) |
| 입찰 자료 | Flashbots·ultrasound·Agnostic·bloXroute 릴레이 | Xatu가 수집한 릴레이 기록 | 사실상 같은 종류 |
| 본 것 | 슬롯 내 시간에 따른 입찰가 중앙값 곡선, 통합 빌더의 낙찰 비중(전체 41% → 표지 슬롯 상위 2,500개에서 65%), MEV 소각 비율, 선두 입찰 취소 시각 | 거래별 지급 구성, 제안자 지급 비율, 공개키 수·격차 | 겹치지 않는다 |
| 청산·대출 프로토콜 | 다루지 않음 | 핵심 | **성립** |
| 블록 내 거래별 지급 분해 | 다루지 않음 | 핵심 | **성립** |
| 수취 대비 제안자 지급 | 다루지 않음(낙찰가의 소각 비율만) | 핵심 | 그 글과는 성립. 아래 Yang 외와는 겹침 |
| 다른 ERC-20 | 다루지 않음. 후속 질문으로 남김 | 담보 자산별 태그 | **성립**. 그 글의 열린 질문에 대한 사례 |
| 일반화 | 9개월 체계 표본 | 사건 1건 | 이번 연구가 **약하다** |

**판정.** 초안 §5의 문장("선행연구는 시장 변동성과 입찰 패턴을 이미 연결했다. 이번 글에서는 개별 담보 자산의 청산과 실제 ETH 지급, 같은 슬롯의 입찰 경쟁을 하나의 사례로 재구성한다")은 **대체로 성립한다.** 청산, 거래별 지급, 지급 비율은 그 글에 없다. 다만 세 가지를 고쳐야 한다.

1. **"같은 슬롯의 입찰 경쟁"은 차별점으로 약하다.** 그 글도 슬롯 안의 입찰 곡선을 빌더 유형별로 봤다. 새로운 것은 경쟁 지표 자체가 아니라 그것을 블록의 거래 구성과 나란히 놓는 것이다.
2. **사건 선정 변수가 그 글의 한계와 같다.** 저자는 댓글에서 변동성 표지를 ETH/USDT에 한정한 것을 후회한다고 썼다 [웹]. D1도 ETH/USDT만 본다. 선정 규칙으로는 문제없지만(사전 고정, 입찰과 무관), "ETH 가격으로 고른 사건에서 실제 지급을 만든 것은 다른 담보 자산이었다"가 나올 수도, 안 나올 수도 있음을 인정해야 한다. 10월 10일에는 LINK가 그랬다.
3. **초안이 인용하지 않은 더 가까운 선행연구가 있다.** Yang·Nayak·Zhang, "Decentralization of Ethereum's Builder Market" [웹: https://arxiv.org/html/2405.01329v5, 2026-12-14 확인].
   - 빌더 이익을 "우선순위 수수료와 빌더 주소로의 직접 이체의 합에서 제안자 지급과 환급을 뺀 것"으로 계산한다. D4의 비율은 사실상 이 정의의 보수(환급 제외)다.
   - "분석한 MEV-Boost 경매의 91.8%가 경쟁적이었다", "슬롯의 MEV가 커질수록 경매가 덜 경쟁적인 경향"이라고 보고한다. 초안의 두 번째·세 번째 질문과 직접 겹친다.
   - 자료 기간은 2022-09 ~ 2024-10이고, 변동성·급락·청산 사건은 분석하지 않는다(내가 읽은 범위 기준. 뒷부분은 요약으로만 확인).
   - 따라서 "빌더가 받은 금액 중 얼마가 제안자에게 갔나"를 새로운 질문처럼 쓰면 안 된다. 새로운 것은 **급락 사건 한 건의 블록 단위에서, 청산 구성과 함께** 본다는 점이다.

**포지셔닝 대안.** 차별점이 약해질 때를 대비해 세 가지를 제안한다. 서로 배타적이지 않다.

| 안 | 한 줄 | 강점 | 약점 |
|---|---|---|---|
| P1 (권고) | 체계 연구 두 편이 남긴 빈칸을 사건 1건의 해부로 채운다. Data Always의 "다른 ERC-20의 역할", Yang 외의 "MEV가 크면 덜 경쟁적"을 공개 자료로 한 사건에서 확인한다 | 선행연구와의 관계가 정직하다. 결과가 선행과 같아도 달라도 글이 된다 | 일반화 불가를 계속 말해야 한다 |
| P2 | 프로토콜 내 빌더 분리(Glamsterdam) 직전 MEV-Boost 경매의 급락기 기록 | 시의성. 메인넷 목표가 2027-01-26이라는 보도가 있다 [웹: 검색 결과, 단일 출처, 원문 미확인] | 일정은 바뀔 수 있다. 틀로만 쓰고 주장에는 쓰지 않는다 |
| P3 | 공개 자료만으로 블록 하나의 가치 흐름을 wei 단위까지 맞추는 방법 | 사건이 밋밋해도(E6) 성립한다. 재현 코드가 곧 기여다 | 발견보다 방법 글이 된다. 독자층이 좁아진다 |

초안 §5 구성에 대한 의견: 네 부분 중 "가치는 어디로 갔나"는 T6·T9·T10 때문에 가장 약한 주장만 허용된다. 제목이 답을 약속하는 형태이므로 "수취 주소에서 본 지급 비율" 정도로 낮추거나, 본문 첫 문단에서 볼 수 있는 범위를 먼저 밝히기를 권한다.

---

## 5. G1 사건 동결 전 고정 체크리스트

입찰 자료를 열기 전에 파일로 고정할 항목이다. ☐는 아직 정해지지 않았거나 문구가 모호한 것이다.

**A. 사건 선정 (D1의 세부)**

- ☐ 탐색 구간의 정확한 UTC 경계. "2026-09-15 ~ 2026-12-14"가 창의 *종료* 시각 기준인지, 양 끝 포함인지.
- ☐ 가격 자료: Binance 현물 ETHUSDT, 봉 해상도(1초 권고), 파일 출처와 sha256.
- ☐ 수익률 정의: 단순 수익률 close(t) ÷ close(t − 600초) − 1 인지, 로그인지, 저가 기준인지. 10월 10일 자료에서 1분봉은 −10.216%(21:20:00 종료), 1초봉은 −11.723%(21:20:27 종료)로 기준점이 27초 다르다 [관측. 1초봉은 21:10~21:30 안에서만 계산].
- ☐ 창을 매초 굴리는지, 고정 10분 구간인지.
- ☐ 기준점의 정의: 창의 마지막 봉의 *종료* 시각인지 시작 시각인지.
- ☐ 결측 봉·거래 정지 구간 처리.
- ☐ 동률·겹치는 창 처리. 최저값 하나만 쓰면 필요 없지만 E6에서 차순위를 허용하면 "겹치지 않는 창" 규칙이 필요하다.
- ☐ 청산이 거의 없는 사건으로 뽑혔을 때의 처리(E6).
- ☐ 사건이 자료 공개 범위 끝(Xatu 릴레이 12-11, 실행 계층 약 12-09~12-12 [추정])에 걸렸을 때: 사건을 바꾸지 않고 자료를 기다린다는 규칙.
- ☐ 선정 스크립트의 커밋 해시와 실행 명령. 실행 전 커밋, 실행 결과는 별도 커밋.

**B. 구간과 비교군 (D2, D3)**

- ☐ 구간 경계의 포함 규칙(시작 포함·종료 제외 권고, 선행과 동일)과 블록 배정 기준(슬롯 시작 시각).
- ☐ 비교군 4주의 정확한 날짜 산식(기준점 − 7·14·21·28일, 같은 UTC 시각).
- ☐ 비교군 주에 또 다른 급변 구간이 있을 때 제외하지 않는다는 규칙(또는 가격만으로 정한 제외 규칙).
- ☐ 후보 구간과 비교군 사이에 메인넷 포크·가스 한도 변경이 있는지 확인(T11).
- ☐ 2025-10-10에 "같은 정의"를 적용하는 범위. 기준점은 D1 규칙을 그날에 적용해 다시 구하는지, 선행의 21:20을 쓰는지. 비교군(직전 4주 금요일) 자료는 현재 레포에 없다(10월 3일·17일만 있음).

**C. 지표 정의 (Q1~Q5, E1~E5)**

- ☐ 청산 이벤트·컨트랙트 주소 허용 목록 파일(프로토콜, 시장, 주소, topic0, 출처 URL). 좁은 정의와 넓은 정의 둘 다.
- ☐ Dep·P·Pay·Ref 계산식과 블록 분류 C1~C4.
- ☐ 지급 비율 대표값(E1), 분모(E2), C2 처리(E5).
- ☐ 경쟁 지표의 t\*(E4), 주 릴레이 선정 규칙, 공개키 라벨 출처.
- ☐ 해부 사례 A·B 선정 규칙과 "비교할 블록 없음" 조건.
- ☐ 순위상관 보고 하한(30블록 제안).

**D. 자료와 재현**

- ☐ 회귀 시험 고정값: 슬롯 12,775,605 전달 값 411.531438495693134164 ETH, 블록 23,549,975 직접 입금 483.589387778364301828 ETH(43건), 우선순위 수수료 0.092013 ETH, Flashbots 입찰 220건·공개키 12개.
- ☐ Xatu `value` 바이트 순서, `gas_price`의 의미(실효 가격 여부), 중복 제거 키.
- ☐ 릴레이별 관측 비율을 계산하는 식(분모 = 구간의 정규 블록 수).
- ☐ 초안 §1 "같은 빌더 공개키" 문장의 처리(E7).

**E. 선정 과정에 입찰이 개입하지 않았다는 증명** (brief 완료 기준 1번)

- ☐ 선정 스크립트가 가격 파일만 읽는다는 것을 코드와 `data/provenance.md`의 수집 시각 순서로 보인다. 입찰·릴레이 파일의 첫 수집 시각이 기준점 동결 커밋보다 뒤여야 한다.
- ☐ 주 릴레이 선정(Q3)은 비교군 구간의 *관측 범위*만 쓰고 사건 구간 입찰을 보기 전에 끝낸다.

---

## 6. 고정 결정(D1~D6)에 대한 의견

바꾸자는 제안은 없다. 문구 보완만 제안한다.

- **D1.** 규칙 자체는 적절하다. 세부(§5 A)가 비어 있어 지금 문구로는 기준점이 수십 초 범위에서 달라질 수 있다.
- **D2.** 대칭 구간은 유지. 초안의 질문 문구를 "하락 구간"과 "저점 직후"로 나눠 묻도록 고칠 것(§3).
- **D3.** 비교 시점이 4개뿐이라 "평시 분포"로 쓰기엔 얇다. 직전 28일 전체 블록의 V(b) 분포에서 사건 블록의 백분위를 구하는 보조 기준을 추가로 제안한다. D3를 대체하지 않는다.
- **D4.** 유지. 분모의 환급 처리(E2)와 대표값(E1)만 정하면 된다.
- **D5.** 유지. T9의 관측(채택 뒤 같은 공개키의 더 높은 입찰)은 사실로만 적고 금액 차이를 "놓친 수익"으로 부르지 않는다.
- **D6.** 유지.

---

## 7. 웹 확인 기록 (모두 2026-12-14)

레포에 내려받은 파일은 없다. 웹 페이지를 읽기만 했으므로 `data/provenance.md`에 추가할 항목이 없다(해당 파일은 계약상 쓰기 금지이기도 하다).

| 출처 | 확인한 것 | 확인하지 못한 것 |
|---|---|---|
| https://ethresear.ch/t/17258 | 제목·저자·게시일, 자료(ETH/USDT 1초봉 2023-01~09, 네 릴레이), 분석 항목, 41%·65% 수치, 후속 질문, 저자 댓글 | 그림 4장의 수치(이미지라 캡션만 읽음). 변동성 산식과 표지 슬롯 총수는 글에 없음 |
| https://raw.githubusercontent.com/ethpandaops/xatu-data/master/schema/mev_relay_.md | `mev_relay_bid_trace`·`mev_relay_proposer_payload_delivered`의 열과 공개 범위, 수집 방식 한 문장 | 수집 대상 릴레이 목록, 폴링 방식, 입찰이 전수인지 여부(문서에 없음) |
| https://raw.githubusercontent.com/ethpandaops/xatu-data/master/schema/canonical_beacon_.md | `canonical_beacon_block`의 열, 정의 문장, 공개 범위, Gloas용 열의 존재 | 문서 뒷부분(proposer_duty 이후)은 읽지 못함. 빈 슬롯 표현 방식은 문서에 없음 |
| https://raw.githubusercontent.com/ethpandaops/xatu-data/master/schema/canonical_execution_.md | 테이블 목록, 거래·트레이스·로그의 열, 블록 번호 범위 0~26,610,000 | 뒷부분은 요약으로만 확인. 블록 번호와 날짜의 대응은 문서에 없음(내 산술 추정) |
| https://raw.githubusercontent.com/ethpandaops/xatu-data/master/README.md | 공개 Parquet 경로 형식, 자료 라이선스 CC BY 4.0, 매일 공개 | 지연 시간 |
| https://arxiv.org/html/2405.01329v5 | 저자, 자료 기간, 빌더 이익 정의, 91.8% 및 MEV와 경쟁성의 관계 문장 | 게재 학회, 경쟁 지수의 정확한 식, 한계 절(IV-A 이후는 요약으로만 확인) |
| 웹 검색("Glamsterdam mainnet activation…") | 2026-12-03 개발자 회의에서 메인넷 목표를 2027-01-26으로 잡았다는 보도가 검색 결과에 있음 | 원문과 공식 발표는 열어 보지 않음. 단일 출처 |
| 웹 검색(블록 23,549,975 관련 분석) | 이 블록을 다룬 글은 검색 결과에 없었음 | 한 번의 검색이다. 최초성 근거로 쓸 수 없다 |

[추정]으로 남긴 것: 2025-10-10 이후의 포크·가스 한도 변경, OEV 회수 경로의 확산과 지급 흐름, 릴레이별 공개 범위·시각 기준 차이, Morpho·Euler·Maker 이벤트명, 실행 계층 자료의 종료 날짜.

---

## 부록 A. 검산 스크립트와 출력

이 보고서에서 스크립트를 뽑아 실행하는 명령(레포 루트에서):

```sh
awk '/^```python$/{f=1;next} /^```$/{f=0} f' reports/g0-fable-methodology.md > /tmp/g0_verify.py
python3 /tmp/g0_verify.py prior-2025-1010
```

```python
"""G0 verification of 2025-10-10 prior numbers. Python >=3.9, stdlib only.
usage: python3 verify.py prior-2025-1010
Reads CSVs only (read-only). Numbers not present in any CSV are flagged MD_ONLY.
"""
import csv, sys, statistics as st
from decimal import Decimal as D, getcontext
from pathlib import Path
getcontext().prec = 60
root = Path(sys.argv[1])
def rows(name):
    with open(root / name, newline='') as f:
        return list(csv.DictReader(f))
def pct(a, b): return float(D(100) * D(a) / D(b))
def ranks(xs):
    order = sorted(range(len(xs)), key=lambda i: xs[i]); r = [0.0] * len(xs); i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and xs[order[j + 1]] == xs[order[i]]: j += 1
        for k in range(i, j + 1): r[order[k]] = (i + j) / 2 + 1
        i = j + 1
    return r
def pearson(a, b):
    ma, mb = sum(a) / len(a), sum(b) / len(b)
    num = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    den = (sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b)) ** 0.5
    return num / den
def spearman(a, b): return pearson(ranks(a), ranks(b))

print('== A. blocks.csv')
B = rows('blocks.csv')
byblk = {int(r['block']): r for r in B}
b1, b2 = byblk[23549963], byblk[23549975]
for r in (b1, b2): print(' ', r['block'], r['utc'], 'slot', r['slot'], 'bid', r['bid_eth'], 'distinct', r['positive_distinct_values'])
print('  dt_seconds', int(b2['unix']) - int(b1['unix']), 'ratio', round(float(b2['bid_eth']) / float(b1['bid_eth']), 4))
print('  rows', len(B), 'unique slots', len({r['slot'] for r in B}), 'unique blocks', len({r['block'] for r in B}))
base = 1760131200  # 2025-10-10 21:20:00 UTC
def win(day, lo, hi):
    t0 = base + (day - 10) * 86400
    return [r for r in B if t0 + 60 * lo <= int(r['unix']) < t0 + 60 * hi]
for day in (3, 10, 17):
    w = win(day, -10, 10); v = [float(r['bid_eth']) for r in w if r['bid_eth']]
    slots = sorted(int(r['slot']) for r in w)
    dist = {}
    for r in w: dist[r['positive_distinct_values']] = dist.get(r['positive_distinct_values'], 0) + 1
    print('  day', day, '21:10-21:30 canonical', len(w), 'slot_span', slots[-1] - slots[0] + 1, 'matched', len(v),
          'median', round(st.median(v), 5), 'max', round(max(v), 5), 'distinct_value_hist', dict(sorted(dist.items())))
for lo, hi in ((-10, 0), (0, 10), (-9, 1), (1, 11)):
    w = win(10, lo, hi); v = [float(r['bid_eth']) for r in w if r['bid_eth']]
    print('  oct10 window', lo, hi, 'n', len(w), 'matched', len(v), 'median', round(st.median(v), 2))
for day in (3, 10, 17):
    d = [r for r in B if r['utc'].startswith('2025-10-%02d' % day)]
    s = sorted(int(r['slot']) for r in d)
    print('  day', day, 'full-day rows', len(d), 'slot span', s[-1] - s[0] + 1, 'missing slots', s[-1] - s[0] + 1 - len(d),
          'matched', sum(1 for r in d if r['bid_eth']), 'coverage%', round(100 * sum(1 for r in d if r['bid_eth']) / len(d), 2),
          'conflicts(distinct>1)', sum(1 for r in d if int(r['positive_distinct_values']) > 1))

print('== B. cohort100.csv')
C = rows('cohort100.csv'); cb = {int(r['block']): r for r in C}
for n in (23549963, 23549975): print(' ', n, {k: cb[n][k] for k in ('utc', 'bid_eth', 'aave_events', 'absorb_events', 'buy_events', 'liquidation_tx', 'link_tx')})
liq = [int(r['liquidation_tx']) for r in C]; link = [int(r['link_tx']) for r in C]
print('  blocks', len(C), 'matched', sum(1 for r in C if r['bid_eth']), 'liquidation_tx total', sum(liq), 'max', max(liq), 'blocks at max', [r['block'] for r in C if int(r['liquidation_tx']) == max(liq)])
print('  link_tx total', sum(link), 'blocks with link', sum(1 for x in link if x), 'top link counts', sorted(link, reverse=True)[:3])
M = [r for r in C if r['bid_eth']]
top10 = sorted(M, key=lambda r: -float(r['bid_eth']))[:10]
print('  top10 by bid: blocks with link_tx>0 =', sum(1 for r in top10 if int(r['link_tx'])), '; list', [(r['block'], round(float(r['bid_eth']), 2), r['liquidation_tx'], r['link_tx']) for r in top10])
bid = [float(r['bid_eth']) for r in M]
print('  spearman(bid, liquidation_tx) n=%d: %.3f ; spearman(bid, link_tx): %.3f' % (len(M), spearman(bid, [int(r['liquidation_tx']) for r in M]), spearman(bid, [int(r['link_tx']) for r in M])))
hi = sorted([r for r in M if int(r['liquidation_tx']) >= 15], key=lambda r: -int(r['liquidation_tx']))
print('  blocks with liquidation_tx>=15:', [(r['block'], r['liquidation_tx'], round(float(r['bid_eth']), 2)) for r in hi])
print('  unmatched blocks with liquidation_tx>0:', [(r['block'], r['liquidation_tx']) for r in C if not r['bid_eth'] and int(r['liquidation_tx'])])
print('  events>tx blocks (multi-event tx exist):', sum(1 for r in C if int(r['aave_events']) + int(r['absorb_events']) > int(r['liquidation_tx'])))

print('== C. payments72.csv (block 23549975)')
P = rows('payments72.csv')
amt = {r['tx_hash']: D(r['direct_to_fee_recipient_ETH']) for r in P}
tags = {r['tx_hash']: set(filter(None, r['event_tags'].split('+'))) for r in P}
direct = [h for h in amt if amt[h] > 0]; total = sum(amt.values())
print('  tx', len(P), 'status', {s: sum(1 for r in P if r['status'] == s) for s in sorted({r['status'] for r in P})}, 'direct payers', len(direct), 'direct sum', total)
print('  entry contracts among direct payers:', sorted({r['entry_contract'] for r in P if amt[r['tx_hash']] > 0}))
strict = {'AaveV3', 'AbsorbDebt'}
groups = [('strict liquidation (AaveV3|AbsorbDebt)', lambda s: bool(s & strict)), ('LINK', lambda s: 'LINK' in s),
          ('LINK & strict', lambda s: 'LINK' in s and bool(s & strict)), ('BuyCollateral only', lambda s: s == {'BuyCollateral'}),
          ('any tag', lambda s: bool(s)), ('no tag', lambda s: not s)]
for label, cond in groups:
    g = [h for h in direct if cond(tags[h])]; v = sum(amt[h] for h in g)
    print('  %-40s n=%2d sum=%s share=%.4f%%' % (label, len(g), v, pct(v, total)))
top = sorted(direct, key=lambda h: -amt[h])
print('  top1 share %.2f%% top2 share %.2f%% top5 share %.2f%%' % tuple(pct(sum(amt[h] for h in top[:k]), total) for k in (1, 2, 5)))
print('  LINK ex-top1 share of ex-top1 total: %.2f%%' % pct(sum(amt[h] for h in direct if 'LINK' in tags[h]) - amt[top[0]], total - amt[top[0]]))

print('== D. proposer payout ratio (block 23549975)')
payout = D('411.531438495693134164')   # MD_ONLY exact wei string (선행글과-LINK-청산.md); CSV float below
prio = D('0.092013')                   # MD_ONLY: not in any CSV
gas = D('0.002728')                    # MD_ONLY
print('  payout md', payout, '| blocks.csv bid', b2['bid_eth'], '| abs diff', abs(payout - D(b2['bid_eth'])))
print('  ratio = payout/(direct+priority) = %.4f%%' % pct(payout, total + prio))
print('  ratio without priority fee      = %.4f%%' % pct(payout, total))
print('  residual direct+prio-payout-gas =', total + prio - payout - gas)
print('  bid/direct for 135.55 block: NOT COMPUTABLE (no payments file for 23549963)')

print('== E. flashbots-12775605.csv')
F = rows('flashbots-12775605.csv')
F = sorted(([int(r['slot_offset_ms']), float(r['bid_eth']), r['builder_pubkey'], r['block_hash'], r['canonical']] for r in F), key=lambda r: (r[0], r[1]))
print('  rows', len(F), 'pubkeys', len({r[2] for r in F}), 'block hashes', len({r[3] for r in F}), 'offset range ms', F[0][0], F[-1][0])
can = [r for r in F if r[4] == 'true']; print('  canonical rows', [(r[0], r[1], r[2][:10]) for r in can])
peak = max(F, key=lambda r: r[1]); print('  peak', peak[0], peak[1], peak[2][:10], 'same pubkey as canonical:', peak[2] == can[0][2])
for off in (-2000, -1000, 0, 916, 966): print('  running max at <=%d ms: %.2f' % (off, max(r[1] for r in F if r[0] <= off)))
print('  rows after canonical bid time', sum(1 for r in F if r[0] > can[0][0]), '; rows with bid > canonical', sum(1 for r in F if r[1] > can[0][1]), [(r[0], round(r[1], 2), r[2][:10]) for r in F if r[1] > can[0][1]])
def lead_changes(sub, mode):
    best = {}; leader = None; n = 0
    for off, v, pk, _, _ in sub:
        best[pk] = v if mode == 'latest' else max(v, best.get(pk, 0))
        new = max(best, key=lambda k: best[k])
        if leader is not None and new != leader: n += 1
        leader = new
    top = sorted(best.values(), reverse=True)
    return n, len(best), (top[0] - top[1]) if len(top) > 1 else None, top[0]
for label, cond in (('all records', lambda o: True), ('offset<=0', lambda o: o <= 0), ('offset<=916 (canonical bid)', lambda o: o <= 916),
                    ('-3000..+2000', lambda o: -3000 <= o <= 2000), ('-2000..0', lambda o: -2000 <= o <= 0)):
    sub = [r for r in F if cond(r[0])]
    for mode in ('max-so-far', 'latest'):
        n, k, gap, top = lead_changes(sub, mode)
        print('  %-28s %-10s bids=%3d pubkeys=%2d lead_changes=%2d top=%.2f top2_gap=%.2f (%.2f%% of top)' % (label, mode, len(sub), k, n, top, gap, 100 * gap / top))
per = {}
for r in F: per[r[2]] = per.get(r[2], 0) + 1
print('  bids per pubkey (sorted):', sorted(per.values(), reverse=True))
dec = sum(1 for pk in per for a, b in zip([r for r in F if r[2] == pk], [r for r in F if r[2] == pk][1:]) if b[1] < a[1])
print('  within-pubkey decreasing consecutive bids (cancel/replace signal):', dec)

print('== F. prices.csv / prices1s.csv')
PR = rows('prices.csv'); d10 = [r for r in PR if r['utc'].startswith('2025-10-10')]
t = {r['utc'][11:16]: r for r in d10}
for s in ('btc', 'eth'):
    print('  %s 21:10 open -> 21:19 close: %.2f%% ; day low %.2f at %s' % (s, 100 * (float(t['21:19'][s + '_close']) / float(t['21:10'][s + '_open']) - 1),
          min(float(r[s + '_low']) for r in d10), min(d10, key=lambda r: float(r[s + '_low']))['utc']))
cl = [float(r['eth_close']) for r in d10]; op = [float(r['eth_open']) for r in d10]
cc = min(((cl[i] / cl[i - 10] - 1, d10[i]['utc']) for i in range(10, len(cl))))
print('  D1 rule on 1m bars, close[t]/close[t-10m]-1, Oct10 UTC day only: min %.3f%% ; window ends at close of minute %s (anchor = +60s)' % (100 * cc[0], cc[1]))
top5 = sorted(((cl[i] / cl[i - 10] - 1, d10[i]['utc'][11:16]) for i in range(10, len(cl))))[:5]
print('  5 lowest rolling 10m returns (minute of last bar):', [(round(100 * a, 3), b) for a, b in top5])
fixed = min(((cl[i + 9] / op[i] - 1, d10[i]['utc']) for i in range(0, len(cl) - 9, 10)))
print('  fixed 10m buckets (hh:m0 open -> hh:m9 close): min %.3f%% bucket start %s' % (100 * fixed[0], fixed[1]))
S = rows('prices1s.csv'); print('  prices1s rows', len(S), S[0]['utc'], S[-1]['utc'])
for s in ('BTC', 'ETH', 'LINK'):
    lo = min(S, key=lambda r: (float(r[s + '_low']), int(r['unix'])))
    print('  %s 1s low %s at %s ; 21:10:00 open %s -> low: %.1f%%' % (s, lo[s + '_low'], lo['utc'], S[0][s + '_open'], 100 * (float(lo[s + '_low']) / float(S[0][s + '_open']) - 1)))
e = [float(r['ETH_close']) for r in S]
r1 = min(((e[i] / e[i - 600] - 1, S[i]['utc']) for i in range(600, len(e))))
print('  1s rolling 600s ETH return inside 21:10-21:30 only (truncated window, n=%d ends): min %.3f%% ending %s' % (len(e) - 600, 100 * r1[0], r1[1]))

print('== G. windows.csv vs recomputation from blocks.csv')
ok = True
for w in rows('windows.csv'):
    day = int(w['start_utc'][8:10]); hh, mm = int(w['start_utc'][11:13]), int(w['start_utc'][14:16])
    lo = (hh - 21) * 60 + mm - 20; sel = win(day, lo, lo + int(w['minutes'])); v = [float(r['bid_eth']) for r in sel if r['bid_eth']]
    same = (len(sel) == int(w['canonical_n']) and len(v) == int(w['matched_n']) and abs(st.median(v) - float(w['median_eth'])) < 1e-9
            and abs(max(v) - float(w['max_eth'])) < 1e-9 and abs(sum(v) - float(w['sum_eth'])) < 1e-6)
    ok &= same
print('  all 14 windows.csv rows reproduced from blocks.csv:', ok)

print('== H. design checks on 2025-10-10 cohort (inputs to Q3/Q5 and D1/D2)')
anchor = '2025-10-10 21:20:00'
print('  top10 bid blocks at/after 1m-anchor %s: %d of 10' % (anchor, sum(1 for r in top10 if r['utc'] >= anchor)))
pre = [r for r in M if r['utc'] < anchor]; post = [r for r in M if r['utc'] >= anchor]
print('  matched pre/post anchor: %d/%d ; sum bid pre %.2f post %.2f ; liquidation_tx pre %d post %d' % (len(pre), len(post), sum(float(r['bid_eth']) for r in pre), sum(float(r['bid_eth']) for r in post),
      sum(int(r['liquidation_tx']) for r in C if r['utc'] < anchor), sum(int(r['liquidation_tx']) for r in C if r['utc'] >= anchor)))
A = max(M, key=lambda r: float(r['bid_eth']))
cand = sorted((r for r in M if r['block'] != A['block']), key=lambda r: (abs(int(r['liquidation_tx']) - int(A['liquidation_tx'])), abs(int(r['block']) - int(A['block']))))
print('  pair rule (A=max bid; B=nearest liquidation_tx count, tie->nearest block): A', A['block'], 'B', cand[0]['block'], 'count diff', abs(int(cand[0]['liquidation_tx']) - int(A['liquidation_tx'])), '; next candidate', cand[1]['block'], cand[1]['liquidation_tx'])
for k in (1, 5, 10, 15):
    sub = [r for r in M if int(r['liquidation_tx']) >= k]
    print('  matched blocks with liquidation_tx>=%d: %d' % (k, len(sub)) + ('' if len(sub) < 5 else ' ; spearman(bid, liquidation_tx) within subset %.3f' % spearman([float(r['bid_eth']) for r in sub], [int(r['liquidation_tx']) for r in sub])))
same = [r for r in F if r[2] == can[0][2]]
pk_peak = max(same, key=lambda r: r[1])
print('  winner pubkey: bids %d ; its max bid %.2f at %+d ms ; winning bid %.2f at %+d ms ; delta %.2f ETH in %d ms' % (len(same), pk_peak[1], pk_peak[0], can[0][1], can[0][0], pk_peak[1] - can[0][1], pk_peak[0] - can[0][0]))
print('  blocks.csv columns:', list(B[0].keys()), '-> builder pubkey for block 23549963 present in any CSV:', any('pubkey' in k for k in list(B[0].keys()) + list(C[0].keys()) + list(P[0].keys())))
```

출력 (2026-12-14, Python 3.9.6, mac-homeserver):

```text
== A. blocks.csv
  23549963 2025-10-10 21:18:59 slot 12775593 bid 135.5546622534834 distinct 1
  23549975 2025-10-10 21:21:23 slot 12775605 bid 411.5314384956931 distinct 1
  dt_seconds 144 ratio 3.0359
  rows 21467 unique slots 21467 unique blocks 21467
  day 3 21:10-21:30 canonical 100 slot_span 100 matched 84 median 0.01409 max 0.33235 distinct_value_hist {'0': 16, '1': 84}
  day 10 21:10-21:30 canonical 100 slot_span 100 matched 92 median 15.47454 max 411.53144 distinct_value_hist {'0': 8, '1': 92}
  day 17 21:10-21:30 canonical 100 slot_span 100 matched 82 median 0.0126 max 0.68437 distinct_value_hist {'0': 18, '1': 82}
  oct10 window -10 0 n 50 matched 48 median 11.54
  oct10 window 0 10 n 50 matched 44 median 21.27
  oct10 window -9 1 n 50 matched 47 median 17.29
  oct10 window 1 11 n 50 matched 45 median 13.65
  day 3 full-day rows 7164 slot span 7200 missing slots 36 matched 5799 coverage% 80.95 conflicts(distinct>1) 0
  day 10 full-day rows 7148 slot span 7200 missing slots 52 matched 6157 coverage% 86.14 conflicts(distinct>1) 0
  day 17 full-day rows 7155 slot span 7200 missing slots 45 matched 5787 coverage% 80.88 conflicts(distinct>1) 0
== B. cohort100.csv
  23549963 {'utc': '2025-10-10 21:18:59', 'bid_eth': '135.5546622534834', 'aave_events': '31', 'absorb_events': '0', 'buy_events': '0', 'liquidation_tx': '31', 'link_tx': '6'}
  23549975 {'utc': '2025-10-10 21:21:23', 'bid_eth': '411.5314384956931', 'aave_events': '26', 'absorb_events': '9', 'buy_events': '8', 'liquidation_tx': '31', 'link_tx': '11'}
  blocks 100 matched 92 liquidation_tx total 524 max 31 blocks at max ['23549963', '23549975']
  link_tx total 123 blocks with link 45 top link counts [11, 8, 6]
  top10 by bid: blocks with link_tx>0 = 8 ; list [('23549975', 411.53, '31', '11'), ('23549978', 194.5, '5', '1'), ('23549970', 191.95, '4', '0'), ('23549977', 163.84, '5', '1'), ('23549976', 146.6, '1', '0'), ('23549963', 135.55, '31', '6'), ('23549979', 127.61, '2', '2'), ('23549973', 116.04, '13', '3'), ('23549980', 95.53, '2', '3'), ('23549968', 93.36, '4', '1')]
  spearman(bid, liquidation_tx) n=92: 0.625 ; spearman(bid, link_tx): 0.405
  blocks with liquidation_tx>=15: [('23549963', '31', 135.55), ('23549975', '31', 411.53), ('23549965', '19', 60.26), ('23549948', '18', 34.12), ('23549971', '17', 77.18), ('23549949', '16', 47.72), ('23549950', '16', 13.09), ('23549967', '16', 53.11), ('23549960', '15', 10.94), ('23549983', '15', 31.45)]
  unmatched blocks with liquidation_tx>0: [('23549946', '2'), ('23549988', '1'), ('23549995', '2'), ('23549998', '1')]
  events>tx blocks (multi-event tx exist): 37
== C. payments72.csv (block 23549975)
  tx 72 status {'error': 3, 'ok': 69} direct payers 43 direct sum 483.589387778364301828
  entry contracts among direct payers: ['0xaD213Ae0b710c7bC6c915984d91baD008b2d3221']
  strict liquidation (AaveV3|AbsorbDebt)   n=31 sum=444.880778523850819343 share=91.9956%
  LINK                                     n=11 sum=358.082507047909973178 share=74.0468%
  LINK & strict                            n=11 sum=358.082507047909973178 share=74.0468%
  BuyCollateral only                       n= 3 sum=3.818327699268227974 share=0.7896%
  any tag                                  n=34 sum=448.699106223119047317 share=92.7851%
  no tag                                   n= 9 sum=34.890281555245254511 share=7.2149%
  top1 share 41.23% top2 share 60.30% top5 share 72.79%
  LINK ex-top1 share of ex-top1 total: 55.84%
== D. proposer payout ratio (block 23549975)
  payout md 411.531438495693134164 | blocks.csv bid 411.5314384956931 | abs diff 3.4164E-14
  ratio = payout/(direct+priority) = 85.0832%
  ratio without priority fee      = 85.0994%
  residual direct+prio-payout-gas = 72.147234282671167664
  bid/direct for 135.55 block: NOT COMPUTABLE (no payments file for 23549963)
== E. flashbots-12775605.csv
  rows 220 pubkeys 12 block hashes 220 offset range ms -8748 1859
  canonical rows [(916, 411.5314384956931, '0xb3b03e65')]
  peak 1859 464.6657197353349 0xb3b03e65 same pubkey as canonical: True
  running max at <=-2000 ms: 13.20
  running max at <=-1000 ms: 234.01
  running max at <=0 ms: 333.98
  running max at <=916 ms: 411.53
  running max at <=966 ms: 423.21
  rows after canonical bid time 27 ; rows with bid > canonical 26 [(966, 423.21, '0x83bee517'), (993, 416.31, '0xb3b03e65'), (995, 414.74, '0xb3b03e65'), (1023, 413.95, '0xb3a6dc1f'), (1096, 417.28, '0xb3b03e65'), (1096, 424.7, '0xb3a6dc1f'), (1101, 427.44, '0xb3b03e65'), (1119, 416.69, '0xb3b03e65'), (1133, 415.14, '0xb3a6dc1f'), (1161, 416.29, '0xb3a6dc1f'), (1165, 419.62, '0xb3b03e65'), (1188, 427.53, '0xb3b03e65'), (1219, 420.72, '0xb3b03e65'), (1230, 440.37, '0x83bee517'), (1249, 429.05, '0xb3b03e65'), (1305, 428.32, '0xb3b03e65'), (1323, 425.55, '0xb3a6dc1f'), (1342, 428.23, '0xb3b03e65'), (1352, 429.06, '0xb3b03e65'), (1443, 443.44, '0xb3b03e65'), (1453, 443.45, '0xb3b03e65'), (1502, 458.25, '0x83bee517'), (1616, 446.31, '0xb3b03e65'), (1624, 460.07, '0xb3b03e65'), (1765, 460.08, '0xb3b03e65'), (1859, 464.67, '0xb3b03e65')]
  all records                  max-so-far bids=220 pubkeys=12 lead_changes=54 top=464.67 top2_gap=6.41 (1.38% of top)
  all records                  latest     bids=220 pubkeys=12 lead_changes=73 top=464.67 top2_gap=6.41 (1.38% of top)
  offset<=0                    max-so-far bids=149 pubkeys=12 lead_changes=38 top=333.98 top2_gap=7.44 (2.23% of top)
  offset<=0                    latest     bids=149 pubkeys=12 lead_changes=50 top=333.98 top2_gap=7.44 (2.23% of top)
  offset<=916 (canonical bid)  max-so-far bids=193 pubkeys=12 lead_changes=47 top=411.53 top2_gap=2.93 (0.71% of top)
  offset<=916 (canonical bid)  latest     bids=193 pubkeys=12 lead_changes=62 top=411.53 top2_gap=2.93 (0.71% of top)
  -3000..+2000                 max-so-far bids=136 pubkeys=12 lead_changes=39 top=464.67 top2_gap=6.41 (1.38% of top)
  -3000..+2000                 latest     bids=136 pubkeys=12 lead_changes=48 top=464.67 top2_gap=6.41 (1.38% of top)
  -2000..0                     max-so-far bids= 38 pubkeys=10 lead_changes=14 top=333.98 top2_gap=7.44 (2.23% of top)
  -2000..0                     latest     bids= 38 pubkeys=10 lead_changes=16 top=333.98 top2_gap=7.44 (2.23% of top)
  bids per pubkey (sorted): [56, 45, 24, 17, 16, 16, 14, 13, 8, 5, 4, 2]
  within-pubkey decreasing consecutive bids (cancel/replace signal): 30
== F. prices.csv / prices1s.csv
  btc 21:10 open -> 21:19 close: -9.14% ; day low 102000.00 at 2025-10-10 21:20:00
  eth 21:10 open -> 21:19 close: -10.22% ; day low 3435.00 at 2025-10-10 21:20:00
  D1 rule on 1m bars, close[t]/close[t-10m]-1, Oct10 UTC day only: min -10.216% ; window ends at close of minute 2025-10-10 21:19:00 (anchor = +60s)
  5 lowest rolling 10m returns (minute of last bar): [(-10.216, '21:19'), (-10.192, '21:20'), (-8.815, '21:18'), (-7.866, '21:16'), (-7.04, '21:17')]
  fixed 10m buckets (hh:m0 open -> hh:m9 close): min -10.216% bucket start 2025-10-10 21:10:00
  prices1s rows 1200 21:10:00 21:29:59
  BTC 1s low 102000.0 at 21:20:11 ; 21:10:00 open 114437.5 -> low: -10.9%
  ETH 1s low 3435.0 at 21:20:25 ; 21:10:00 open 3898.92 -> low: -11.9%
  LINK 1s low 7.9 at 21:21:32 ; 21:10:00 open 19.61 -> low: -59.7%
  1s rolling 600s ETH return inside 21:10-21:30 only (truncated window, n=600 ends): min -11.723% ending 21:20:27
== G. windows.csv vs recomputation from blocks.csv
  all 14 windows.csv rows reproduced from blocks.csv: True
== H. design checks on 2025-10-10 cohort (inputs to Q3/Q5 and D1/D2)
  top10 bid blocks at/after 1m-anchor 2025-10-10 21:20:00: 8 of 10
  matched pre/post anchor: 48/44 ; sum bid pre 1086.17 post 2316.68 ; liquidation_tx pre 295 post 229
  pair rule (A=max bid; B=nearest liquidation_tx count, tie->nearest block): A 23549975 B 23549963 count diff 0 ; next candidate 23549965 19
  matched blocks with liquidation_tx>=1: 74 ; spearman(bid, liquidation_tx) within subset 0.437
  matched blocks with liquidation_tx>=5: 40 ; spearman(bid, liquidation_tx) within subset 0.195
  matched blocks with liquidation_tx>=10: 20 ; spearman(bid, liquidation_tx) within subset 0.309
  matched blocks with liquidation_tx>=15: 10 ; spearman(bid, liquidation_tx) within subset 0.840
  winner pubkey: bids 56 ; its max bid 464.67 at +1859 ms ; winning bid 411.53 at +916 ms ; delta 53.13 ETH in 943 ms
  blocks.csv columns: ['utc', 'unix', 'slot', 'block', 'hash', 'bid_eth', 'positive_distinct_values'] -> builder pubkey for block 23549963 present in any CSV: False
```

## 부록 B. 입력 파일 sha256

```text
c1879bf44c230a62fac610273a69c1e2266118192e9805e92f7b24546e8a506f  prior-2025-1010/blocks.csv
610b959e6a1c4ed80a8d2e218d3366749b7942cd322739e660f02fc734080939  prior-2025-1010/cohort100.csv
2d0a0ccf5e665b323782e4471528c5cb4dd0c6193131643bff03863407007162  prior-2025-1010/flashbots-12775605.csv
dce01b226731a9c9f4a9b64ad1dfceda0581dbead8898ac7d0bb5104545406b8  prior-2025-1010/payments72.csv
4e614c4689738ee9cf71e21e65020ef2a7b9a6b8fbbd0c945c10abdac99d0d12  prior-2025-1010/prices.csv
1a3759462295b8855e611181c39395eae5eecef29a4926e8159e6b220ac399cc  prior-2025-1010/prices1s.csv
b496cc6a10bd22d88ea1f206bf489ad619dc132bcd0ccb8dc49577a224a2d0bb  prior-2025-1010/windows.csv
```
