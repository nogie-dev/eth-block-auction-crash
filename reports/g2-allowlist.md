# G2 청산 태깅 allowlist (동결)

- 작성: Claude Fable · 브랜치 `fable/methodology` · 검증일 2026-12-14 UTC (한국 시각 12-15) · 범위 결정 반영 2026-12-15 KST
- 기계 판독 파일: [`data/liquidation-allowlist.json`](../data/liquidation-allowlist.json)
- 따르는 정의: [`docs/decisions.md`](../docs/decisions.md) Q1·E3, [`reports/g0-fable-methodology.md`](g0-fable-methodology.md) §2 Q1
- G1 기준점: 2026-12-04T22:48:49Z ([`reports/g1-event-selection.md`](g1-event-selection.md))

**이 목록은 사건 구간과 비교군의 실행 계층 로그를 보기 전에 동결했다.** 검증에 쓴 것은 공식 주소록, 소스 코드, Blockscout의 검증된 ABI, 팩토리의 생성 이벤트뿐이다. 사건 구간의 청산 로그는 조회하지 않았다. 이후 사건 데이터를 근거로 항목을 더하거나 빼지 않는다.

수치 표기는 G0 보고서와 같다. [관측]은 부록 A 스크립트 출력이나 `data/raw/g2-allowlist/`의 응답에서 직접 센 값, [웹]은 2026-12-14에 해당 URL에서 받은 파일의 내용이다. 받은 파일의 URL·시각·sha256은 [`data/provenance.md`](../data/provenance.md)와 JSON의 `address_source`·`event_source`에 있다.

## 0. 요약

1. **넓은 정의에 8개 프로토콜이 들어간다**(Aave는 V2·V3·V4를 따로 셈): Aave V3(시장 4개), Aave V4(스포크 17개), Aave V2(본 시장), SparkLend, Compound III(시장 6개), Morpho(Blue·Midnight·PreLiquidation), Euler v2, Sky(Maker). L1 이벤트를 내는 주소는 1,069개, L2는 50개다 [관측].
2. **좁은 정의는 선행 분석과 같다**: Aave V3 Core의 `LiquidationCall`, Compound III USDC·USDT의 `AbsorbDebt`. 세 topic0가 `prior-2025-1010/deepen.py`의 값과 일치한다 [관측].
3. **Aave V4(스포크 17개)와 Aave V2 본 시장은 seo의 결정으로 넓은 정의에 포함됐다**(2026-12-15 02:24 KST). 처음 동결 때는 Q1 문구의 범위 밖이라 결정 대기로 분리해 두었던 항목이다. 주소와 이벤트는 바뀌지 않았고 집합 소속만 바뀌었다(§4).
4. **Morpho Blue 한 건은 ABI 대조가 불가능했다.** 이벤트가 라이브러리에 선언돼 검증된 ABI에 없다. 사건 구간 밖인 2025-10-10 블록의 로그로 topic0를 대신 확인했다(§1).

## 1. 검증 방법

항목마다 네 단계를 거쳤다. 하나라도 통과하지 못한 항목은 목록에 넣지 않았다.

| 단계 | 내용 | 자료 |
|---|---|---|
| 주소 | 프로토콜이 직접 관리하는 주소록에서 메인넷 주소를 읽는다 | Aave 주소록, Spark 주소 레지스트리, Compound `roots.json`, Morpho 문서·SDK, Euler `CoreAddresses.json`, Sky chainlog |
| 이벤트 | 프로토콜 소스의 이벤트 선언에서 표준 서명을 만든다 | 각 저장소의 인터페이스·이벤트 라이브러리 |
| topic0 | 서명의 keccak-256을 직접 계산한다 | 부록 A (표준 라이브러리만 사용) |
| 온체인 대조 | Blockscout에서 해당 주소가 검증된 컨트랙트이고, 본체나 구현체의 ABI에 같은 topic0의 이벤트가 있는지 확인한다 | `eth.blockscout.com/api/v2/smart-contracts/{주소}` |

- 온체인 대조 결과는 78건 모두 통과다(처음 동결한 60건과 뒤에 포함이 결정된 18건) [관측]. Morpho Blue는 ABI에 이벤트가 없어, 같은 주소·같은 topic0의 로그가 블록 23,549,900~23,549,999(2025-10-10)에 47건 있고 토픽 4개·데이터 5워드로 선언과 맞는 것으로 대신 확인했다 [관측].
- **팩토리 집합.** Euler v2 볼트와 Morpho PreLiquidation 컨트랙트는 주소가 고정돼 있지 않다. 공식 팩토리가 블록 26,560,184까지 만든 프록시 전부로 고정했다. 이 블록은 기준점 + 60분(23:48:49Z) 직전의 마지막 블록이다(23:48:47Z) [관측]. 팩토리의 생성 이벤트만 조회했다.
  - Euler v2: 915개. 같은 블록에서 팩토리의 `getProxyListLength()`가 915를 돌려줘 일치한다 [관측].
  - Morpho PreLiquidation: 122개. 첫 번째 컨트랙트의 ABI에 `PreLiquidate`가 있다 [관측].
  - 두 팩토리 모두 마지막 생성이 분석 구간 시작보다 앞이다(Euler의 마지막 생성 블록은 26,547,658) [관측].

## 2. 넓은 정의 (본문 수치, E3)

본문의 "청산 관련 거래"는 아래 **L1 이벤트가 1개 이상 있는 거래**다. L2는 따로 세며 L2만으로는 청산 관련 거래가 되지 않는다. A는 담보 자산을 읽는 용도일 뿐 건수에 넣지 않는다.

| 프로토콜 | 시장 | 주소 | 이벤트 (층) | 집합 | 온체인 대조 |
|---|---|---|---|---|---|
| Aave V3 | Ethereum Core | `0x87870Bca3F3fD6335C3F4ce8392D69350B4fA4E2` | LiquidationCall (L1) | narrow·broad | pass |
| Aave V3 | Ethereum Lido (Prime) | `0x4e033931ad43597d96D6bcc25c280717730B58B1` | LiquidationCall (L1) | broad | pass |
| Aave V3 | Ethereum EtherFi | `0x0AA97c284e98396202b6A04024F5E2c65026F3c0` | LiquidationCall (L1) | broad | pass |
| Aave V3 | Ethereum Horizon RWA | `0xAe05Cd22df81871bc7cC2a04BeCfb516bFe332C8` | LiquidationCall (L1) | broad | pass |
| SparkLend (Aave V3 fork) | Ethereum | `0xC13e21B648A5Ee794902342038FF3aDAB66BE987` | LiquidationCall (L1) | broad | pass |
| Compound III | cUSDCv3 | `0xc3d688B66703497DAA19211EEdff47f25384cdc3` | AbsorbDebt (L1), AbsorbCollateral (A), BuyCollateral (L2) | narrow·broad | pass |
| Compound III | cUSDTv3 | `0x3Afdc9BCA9213A35503b077a6072F3D0d5AB0840` | AbsorbDebt (L1), AbsorbCollateral (A), BuyCollateral (L2) | narrow·broad | pass |
| Compound III | cWETHv3 | `0xA17581A9E3356d9A858b789D68B4d866e593aE94` | AbsorbDebt (L1), AbsorbCollateral (A), BuyCollateral (L2) | broad | pass |
| Compound III | cWstETHv3 | `0x3D0bb1ccaB520A66e607822fC55BC921738fAFE3` | AbsorbDebt (L1), AbsorbCollateral (A), BuyCollateral (L2) | broad | pass |
| Compound III | cUSDSv3 | `0x5D409e56D886231aDAf00c8775665AD0f9897b56` | AbsorbDebt (L1), AbsorbCollateral (A), BuyCollateral (L2) | broad | pass |
| Compound III | cWBTCv3 | `0xe85Dc543813B8c2CFEaAc371517b925a166a9293` | AbsorbDebt (L1), AbsorbCollateral (A), BuyCollateral (L2) | broad | pass |
| Morpho | Morpho Blue singleton | `0xBBBBBbbBBb9cC5e90e3b3Af64bdAF62C37EEFFCb` | Liquidate (L1) | broad | ABI 불가, 로그로 확인 |
| Morpho | Morpho Midnight (fixed rate) | `0x471686c42792F93528B000beF54bC10E3aa2045f` | Liquidate (L1) | broad | pass |
| Sky (Maker) | Dog, liquidations 2.0, all ilks including Lockstake | `0x135954d155898D42C90D2a57824C690e0c7BEf1B` | Bark (L1) | broad | pass |
| Aave V4 | 스포크 17개 (`AaveV4Ethereum` 14개, `AaveV4EthereumSentoraCurated` 3개) | JSON 참조 | LiquidationCall, V4 서명 (L1) | broad | pass |
| Aave V2 | Ethereum 본 시장 | `0x7d2768dE32b0b80b7a3454c06BdAc94A69DDc7A9` | LiquidationCall, V3와 같은 topic0 (L1) | broad | pass |
| Sky (Maker) | Clipper 44개 (`MCD_CLIP_*` 42개, `LOCKSTAKE_CLIP` 2개) | JSON 참조 | Take (L2) | broad | pass |
| Euler v2 | 공식 팩토리가 만든 볼트 915개 | JSON `factory_sets` | Liquidate (L1) | broad | pass |
| Morpho | PreLiquidation 컨트랙트 122개 | JSON `factory_sets` | PreLiquidate (L1) | broad | pass |

이벤트 서명과 topic0 [관측: 부록 A]

| 이벤트 | 층 | 표준 서명 | topic0 |
|---|---|---|---|
| aave_v3_liquidation_call | L1 | `LiquidationCall(address,address,address,uint256,uint256,address,bool)` | `0xe413a321e8681d831f4dbccbca790d2952b56f977908e45be37335533e005286` |
| comet_absorb_debt | L1 | `AbsorbDebt(address,address,uint256,uint256)` | `0x1547a878dc89ad3c367b6338b4be6a65a5dd74fb77ae044da1e8747ef1f4f62f` |
| comet_absorb_collateral | A | `AbsorbCollateral(address,address,address,uint256,uint256)` | `0x9850ab1af75177e4a9201c65a2cf7976d5d28e40ef63494b44366f86b2f9412e` |
| comet_buy_collateral | L2 | `BuyCollateral(address,address,uint256,uint256)` | `0xf891b2a411b0e66a5f0a6ff1368670fefa287a13f541eb633a386a1a9cc7046b` |
| morpho_blue_liquidate | L1 | `Liquidate(bytes32,address,address,uint256,uint256,uint256,uint256,uint256)` | `0xa4946ede45d0c6f06a0f5ce92c9ad3b4751452d2fe0e25010783bcab57a67e41` |
| morpho_preliquidate | L1 | `PreLiquidate(bytes32,address,address,uint256,uint256,uint256)` | `0xd5b01f148b35d6069b626af105bf8881bc2e30ee1ce3de4630903abab0ba8580` |
| morpho_midnight_liquidate | L1 | `Liquidate(address,bytes32,address,uint256,uint256,address,bool,address,address,uint256,uint256,uint256)` | `0xb137b989b9fd54b984273db8f16364f52f383aaca56076a320c1896e9fc2dad9` |
| euler_v2_liquidate | L1 | `Liquidate(address,address,address,uint256,uint256)` | `0x8246cc71ab01533b5bebc672a636df812f10637ad720797319d5741d5ebb3962` |
| sky_dog_bark | L1 | `Bark(bytes32,address,uint256,uint256,uint256,address,uint256)` | `0x85258d09e1e4ef299ff3fc11e74af99563f022d21f3f940db982229dc2a3358c` |
| sky_clipper_take | L2 | `Take(uint256,uint256,uint256,uint256,uint256,uint256,address)` | `0x05e309fd6ce72f2ab888a20056bb4210df08daed86f21f95053deb19964d86b1` |
| aave_v4_liquidation_call | L1 | `LiquidationCall(uint256,uint256,address,address,bool,uint256,uint256,(int256,int256,uint256),uint256,uint256,uint256)` | `0x2a1f12d996f530f89d8038aa293f9fde81cac44b6dfd6225e3358d09b78a4a37` |

**포크 포함 기준.** Q1은 "같은 이벤트를 쓰는 포크"를 포함하라고만 한다. 기준을 다음과 같이 정했다: DefiLlama가 Aave V3의 포크로 분류하고 이더리움 TVL이 1억 달러 이상인 프로토콜. 2026-12-14T16:34Z 스냅숏에서 이 조건을 만족하는 것은 SparkLend(27.1억 달러) 하나다. 다음 순위인 Seamless V2는 400만 달러다 [웹: `api.llama.fi/protocols`]. 이 TVL은 사건 뒤 시점의 값이다. 순위 간격이 세 자릿수라 사건 전 시점으로 바꿔도 결과가 달라질 가능성은 낮다고 보지만 확인하지는 않았다.

## 3. 좁은 정의 (2025-10-10 선행 분석과 동일)

`prior-2025-1010/deepen.py`의 `strict` 집합을 그대로 옮겼다. JSON에서 `sets`에 `narrow`가 있는 항목이다.

| 층 | 주소 | 이벤트 |
|---|---|---|
| L1 | Aave V3 Core 풀 `0x87870Bca3F3fD6335C3F4ce8392D69350B4fA4E2` | `LiquidationCall` |
| L1 | Compound III cUSDCv3 `0xc3d688B66703497DAA19211EEdff47f25384cdc3`, cUSDTv3 `0x3Afdc9BCA9213A35503b077a6072F3D0d5AB0840` | `AbsorbDebt` |
| L2 (선행은 `buy_events`로 따로 셈) | 위 두 Comet | `BuyCollateral` |

- 선행 코드의 주소 3개와 topic0 3개가 이 목록과 같다 [관측: 부록 A, `deepen.py` 46~51행].
- 2025-10-10 수치(31건, 524건)와 직접 비교하는 표는 이 정의로만 만든다(Q1).
- 참고로, 위의 Morpho 서명 확인에서 본 2025-10-10 100블록 구간의 Morpho Blue `Liquidate` 로그 47건은 좁은 정의에 잡히지 않는다 [관측]. 넓은 정의를 2025-10-10에 적용하면 건수가 달라진다는 뜻이다. 거래 수로는 세지 않았다.

## 4. 범위 결정 기록: Aave V4와 Aave V2 포함

| 항목 | 내용 |
|---|---|
| 결정 | Aave V4(스포크 17개)와 Aave V2 본 시장을 넓은 정의에 포함한다 |
| 결정자·시각 | seo, 2026-12-15 02:24 KST (2026-12-14 17:24 UTC). Muse의 과제 파일로 전달받았다 |
| 처음 동결 때의 상태 | 커밋 `f4739e4`에서 두 항목은 주소·이벤트 검증을 마쳤으나 `pending_scope_decision`으로 분리돼 어느 정의에도 들어가지 않았다 |
| 이번 변경 | 18개 항목의 `sets`를 `broad`로 바꾸고 `entries`로 옮겼다. 주소, 이벤트 서명, topic0, 검증 결과는 그대로다. 결정은 JSON의 `scope_decisions`에도 기록했다 |

**결정 근거.**

- Q1은 "Aave V3 … 같은 이벤트를 쓰는 포크", 첫 과제는 "Aave V3 메인넷 시장들과 주요 포크"라고 적어, V3 시장도 포크도 아닌 두 항목은 문구상 범위 밖이었다. 그래서 임의로 넣지 않고 결정을 요청했다.
- Aave V4는 DefiLlama 기준 이더리움 TVL이 7.1억 달러로 Compound III(8.9억)에 가깝고 Euler v2(0.3억)보다 크다 [웹]. 빼면 V4 청산이 "청산과 무관한 지급"으로 분류된다.
- Aave V2 본 시장(`0x7d2768dE32b0b80b7a3454c06BdAc94A69DDc7A9`)은 TVL이 0.56억 달러로 작지만 [웹], V3와 topic0가 같은 `LiquidationCall`을 내므로 넣는 비용이 없다.
- 두 항목의 검증(공식 주소록, 소스의 이벤트 선언, Blockscout ABI 대조 18건 통과)은 2026-12-14에 끝나 있었다 [관측].

**동결과의 관계.** 이 결정은 사건 구간 로그를 근거로 하지 않았다. 나는 결정 전후로 사건 구간과 비교군의 청산 로그를 조회하지 않았다. 이 갱신을 시작할 때 머지한 main(`6641ad1`)의 `data/provenance.md`에서 `canonical_execution_logs`로 기록된 수집은 파일 하나(블록 26,358,000 묶음)의 footer와 `block_number` 열 표본 2행뿐이다. 다른 워커가 그 밖의 로그를 보았는지는 이 기록만으로는 판정하지 못한다. 이 결정은 Q1의 문구를 넓히는 것이므로 `docs/decisions.md` Q1에도 반영해야 한다(Muse 담당).

## 5. 제외 항목과 이유

| 제외 항목 | 이유 |
|---|---|
| Aave V3 포크 중 SparkLend 외 전부 (Seamless V2, Kinza, ZeroLend 등) | §2의 TVL 기준 미달. 이더리움 TVL이 400만 달러 이하 [웹] |
| Aave V2 포크 (Radiant V2, UwU Lend 등) | V3 포크가 아니고 이더리움 TVL이 13만 달러 이하 [웹] |
| Aave V2 AMM·Arc 시장 | §4의 결정은 본 시장만 대상이다. 주소록에 파일은 있으나 검증하지 않았다 |
| Aave V4 Arc (`AaveV4Arc.sol`) | 이더리움 메인넷이 아니다. 주소록 주석의 탐색기가 `explorer.arc.io`다 [웹] |
| Aave V4의 Treasury·Tokenization 스포크, Hub | 주소록에서 `ISpoke` 타입으로 선언된 스포크만 청산 이벤트 대상으로 확인했다. 나머지는 검증하지 않았다 |
| Compound III `AbsorbCollateral`의 건수 집계 | `AbsorbDebt`와 같은 청산에서 함께 나온다. 이중 집계를 피하려고 자산 태그(A)로만 쓴다 |
| Compound V2 | Q1·과제 범위 밖 |
| Morpho Optimizer (구 Aave·Compound 최적화 계층) | 검증하지 않았다. Morpho의 범위는 Blue·Midnight·PreLiquidation으로 한정했다 |
| Euler v1 | 검증하지 않았다. 받은 주소 파일(`euler-interfaces`의 `CoreAddresses.json`)은 v2 팩토리 기준이다 |
| Euler v2 팩토리 밖에서 배포된 볼트, 블록 26,560,184 이후 생성 볼트 | 공식 팩토리 생성 여부로만 판정한다. 그 밖의 주소는 같은 서명의 이벤트를 내도 태그하지 않는다 |
| Maker 구 청산 모듈 (`Cat`의 `Bite`, Flipper) | 현재 chainlog에 `MCD_CAT`이 없다 [웹] |
| Sky chainlog의 `MCD_CLIP_CALC_*`, `CLIPPER_MOM`, `CLIP_FAB` 등 | 경매 가격 계산·관리 컨트랙트라 `Take`를 내지 않는다 |
| Q1에 없는 대출·CDP 프로토콜 (Fluid, Maple, Liquity, Curve LlamaLend, crvUSD 등) | Q1·과제 범위 밖이라 평가하지 않았다. 아래 한계 참조 |

## 6. 사용 규칙과 주의

- **일치 조건.** 로그의 주소가 목록의 주소와 같고(대소문자 무시) topic0가 그 항목의 이벤트와 같을 때만 태그한다. topic0만 같은 다른 주소의 로그는 태그하지 않는다. 태그는 거래 해시 단위다.
- **Sky의 L1·L2.** `Bark`는 금고를 압류하고 경매를 여는 거래이고, 담보를 사는 거래는 `Take`다. 빌더 지급이 붙는 쪽은 `Take`일 가능성이 높은데 이는 L2다. Compound III의 `AbsorbDebt`(L1)·`BuyCollateral`(L2)과 같은 구조다. 따라서 Sky·Compound의 담보 매입 거래는 본문의 "청산 관련 거래" 건수에 들어가지 않고 L2 건수로 따로 보고된다.
- **자산 태그.** 담보 자산을 읽는 위치는 JSON의 `events.*.note`에 적었다. Aave V3·Comet·Midnight는 토픽에서 바로 읽힌다. Morpho Blue·PreLiquidation은 시장 ID만 나오므로 `idToMarketParams` 조회가 필요하다. Euler v2의 `collateral`은 기초 토큰이 아니라 담보 볼트 주소다. Sky의 `Take`는 어느 Clipper가 냈는지로 담보 종류를 안다.
- **Morpho PreLiquidation.** 차입자가 사전에 허용한 경우에만 쓰이는 부분 청산이다. Morpho 본체에서는 `Liquidate`가 아니라 상환·담보 인출로 기록되므로 본체 이벤트만으로는 잡히지 않아 따로 넣었다.
- **Euler 볼트 915개에는 청산이 일어날 수 없는 볼트도 들어 있을 수 있다.** 팩토리가 만든 프록시 전부를 넣었기 때문이다. 그런 주소는 `Liquidate`를 내지 않으므로 결과에 영향이 없다.

## 7. 한계

- **소스와 배포본의 차이.** 이벤트 선언은 각 저장소의 기본 브랜치에서 읽었다. 배포본이 다른 버전일 수 있으나, Blockscout의 검증된 ABI와 topic0가 일치하므로 서명 자체는 배포본 기준으로 확인됐다. Morpho Blue만 로그로 확인했다.
- **온체인 대조의 근거가 Blockscout 하나다.** 다른 탐색기나 노드로 교차 확인하지 않았다.
- **넓은 정의는 메인넷 대출 시장 전체가 아니다.** Q1이 정한 프로토콜과 §4의 결정으로 더한 Aave V4·V2만 다룬다. DefiLlama 스냅숏에서 이더리움 TVL이 1억 달러를 넘는데 목록에 없는 대출·CDP 프로토콜은 Maple(6.6억), Fluid(3.4억), Cooler Loans(1.7억), cap(1.2억), Liquity V1(1.0억)이다 [웹]. 이들의 청산은 "청산 이벤트가 없는 거래"로 남는다. 원고에서는 "허용 목록에 있는 8개 프로토콜 기준"이라고 써야 한다.
- **TVL 스냅숏은 사건 뒤(2026-12-14) 값이다.** 포크 기준과 위 비교에만 썼고 항목 선정에 사건 구간 로그는 쓰지 않았다.
- **기록되지 않은 조회 4건.** Blockscout의 `getblocknobytime` 1건과 `eth-rpc` 3건(`eth_call` 1건, `eth_getBlockByNumber` 2건)은 응답 해시를 남기지 못했다. 결과는 §1에 적은 값(블록 26,560,184, 23:48:47Z, 915)이다. 다음 블록 26,560,185는 23:48:59Z였다.
- **담보 자산 식별에 필요한 조회는 이 목록에 없다.** Morpho 시장 파라미터, Euler 볼트의 기초 자산, Aave V4 리저브 ID 대응은 G2 파이프라인에서 따로 받아야 한다.

## 부록 A. 검증 스크립트와 출력

보고서에서 스크립트를 뽑아 실행하는 명령(레포 루트에서):

```sh
awk '/^```python$/{f=1;next} /^```$/{f=0} f' reports/g2-allowlist.md > /tmp/g2_check.py
python3 /tmp/g2_check.py data/liquidation-allowlist.json          # 오프라인
python3 /tmp/g2_check.py data/liquidation-allowlist.json --abi    # Blockscout ABI 재대조 (네트워크)
```

```python
"""G2 allowlist check. Python >=3.9, stdlib only.
usage: python3 g2_check.py data/liquidation-allowlist.json            (offline: topic0, checksums, counts)
       python3 g2_check.py data/liquidation-allowlist.json --abi      (network: Blockscout verified-ABI check)
"""
import json, sys, time, urllib.request

RC = [0x1, 0x8082, 0x800000000000808A, 0x8000000080008000, 0x808B, 0x80000001, 0x8000000080008081,
      0x8000000000008009, 0x8A, 0x88, 0x80008009, 0x8000000A, 0x8000808B, 0x800000000000008B,
      0x8000000000008089, 0x8000000000008003, 0x8000000000008002, 0x8000000000000080, 0x800A,
      0x800000008000000A, 0x8000000080008081, 0x8000000000008080, 0x80000001, 0x8000000080008008]
ROT = [[0, 36, 3, 41, 18], [1, 44, 10, 45, 2], [62, 6, 43, 15, 61], [28, 55, 25, 21, 56], [27, 20, 39, 8, 14]]
M = (1 << 64) - 1
def rol(x, n): return ((x << n) | (x >> (64 - n))) & M if n else x
def keccak256(data):
    p = bytearray(data); p.append(0x01)
    while len(p) % 136: p.append(0)
    p[-1] |= 0x80
    A = [[0] * 5 for _ in range(5)]
    for off in range(0, len(p), 136):
        for i in range(17): A[i % 5][i // 5] ^= int.from_bytes(p[off + 8 * i: off + 8 * i + 8], 'little')
        for rc in RC:
            C = [A[x][0] ^ A[x][1] ^ A[x][2] ^ A[x][3] ^ A[x][4] for x in range(5)]
            D = [C[(x - 1) % 5] ^ rol(C[(x + 1) % 5], 1) for x in range(5)]
            A = [[A[x][y] ^ D[x] for y in range(5)] for x in range(5)]
            B = [[0] * 5 for _ in range(5)]
            for x in range(5):
                for y in range(5): B[y][(2 * x + 3 * y) % 5] = rol(A[x][y], ROT[x][y])
            A = [[B[x][y] ^ ((~B[(x + 1) % 5][y]) & B[(x + 2) % 5][y]) for y in range(5)] for x in range(5)]
            A[0][0] ^= rc
    return '0x' + b''.join(A[i % 5][i // 5].to_bytes(8, 'little') for i in range(4)).hex()
def checksum(addr):
    a = addr.lower()[2:]; h = keccak256(a.encode())[2:]
    return '0x' + ''.join(c.upper() if int(h[i], 16) >= 8 else c for i, c in enumerate(a))

assert keccak256(b'') == '0xc5d2460186f7233c927e7db2dcc703c0e500b653ca82273b7bfad8045d85a470'
doc = json.load(open(sys.argv[1]))
E = doc['events']
print('== events (topic0 recomputed from signature)')
for k, e in E.items():
    assert keccak256(e['signature'].encode()) == e['topic0'], k
    print(' ', e['layer'], e['topic0'], k)
PRIOR = {'aave_v3_liquidation_call': '0xe413a321e8681d831f4dbccbca790d2952b56f977908e45be37335533e005286',
         'comet_absorb_debt': '0x1547a878dc89ad3c367b6338b4be6a65a5dd74fb77ae044da1e8747ef1f4f62f',
         'comet_buy_collateral': '0xf891b2a411b0e66a5f0a6ff1368670fefa287a13f541eb633a386a1a9cc7046b'}  # prior-2025-1010/deepen.py
print('  topic0 equal to prior-2025-1010/deepen.py for 3 events:', all(E[k]['topic0'] == v for k, v in PRIOR.items()))
rows = doc['entries'] + doc['factory_sets']
pend = doc['pending_scope_decision']['entries']
addrs = []
for r in rows + pend:
    for a in ([r['address']] if 'address' in r else r['addresses'] + [r['factory']]):
        assert checksum(a) == a, a
    assert all(x in E for x in r['events']) and r['verified_date_utc'] and r['address_source'] and r['event_source']
    if 'addresses' in r: assert len(r['addresses']) == r['count'] == len(set(r['addresses']))
    if r in rows: addrs += [r['address']] if 'address' in r else r['addresses']
assert len(addrs) == len(set(a.lower() for a in addrs))
print('== entries: fixed', len(doc['entries']), '; factory sets', [(f['id'], f['count']) for f in doc['factory_sets']], '; emitter addresses total', len(addrs))
for s in ('narrow', 'broad'):
    for layer in ('L1', 'L2'):
        sel = [(r['id'], len(r.get('addresses', [0]))) for r in rows if s in r['sets'] and any(E[x]['layer'] == layer for x in r['events'])]
        protos = sorted({r['protocol'] for r in rows if s in r['sets'] and any(E[x]['layer'] == layer for x in r['events'])})
        print('  %-6s %s: entries %d, emitter addresses %d, protocols %s' % (s, layer, len(sel), sum(n for _, n in sel), protos))
print('  narrow L1 ids:', [r['id'] for r in rows if 'narrow' in r['sets']])
print('  onchain_check results:', {v: sum(1 for r in rows + pend if (r['onchain_check'].get('fallback_result') or r['onchain_check']['result']) == v) for v in ('pass', 'fail')},
      '; primary ABI check failed and replaced by fallback:', [r['id'] for r in rows if r['onchain_check'].get('fallback_result')])
print('== pending scope decision (not in broad):', len(pend), sorted({r['protocol'] for r in pend}))

if '--abi' in sys.argv:
    def get(url):
        time.sleep(0.35)
        with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'research-script'}), timeout=60) as r: return json.load(r)
    def typ(i): return '(' + ','.join(typ(c) for c in i['components']) + ')' + i['type'][5:] if i['type'].startswith('tuple') else i['type']
    def topics(addr):
        d = get('https://eth.blockscout.com/api/v2/smart-contracts/' + addr)
        abis = [d] + [get('https://eth.blockscout.com/api/v2/smart-contracts/' + i['address_hash']) for i in d.get('implementations') or []]
        return d.get('is_verified'), {keccak256((e['name'] + '(' + ','.join(typ(i) for i in e['inputs']) + ')').encode()) for a in abis for e in a.get('abi') or [] if e.get('type') == 'event'}
    bad = []
    for r in doc['entries'] + pend:
        ok, t = topics(r['address'])
        if not ok or not all(E[x]['topic0'] in t for x in r['events']): bad.append(r['id'])
    print('== Blockscout ABI check: contracts', len(doc['entries'] + pend), 'failed', bad)
```

오프라인 출력 (범위 결정 반영 뒤 재실행, 2026-12-14 UTC, Python 3.9.6):

```text
== events (topic0 recomputed from signature)
  L1 0xe413a321e8681d831f4dbccbca790d2952b56f977908e45be37335533e005286 aave_v3_liquidation_call
  L1 0x1547a878dc89ad3c367b6338b4be6a65a5dd74fb77ae044da1e8747ef1f4f62f comet_absorb_debt
  A 0x9850ab1af75177e4a9201c65a2cf7976d5d28e40ef63494b44366f86b2f9412e comet_absorb_collateral
  L2 0xf891b2a411b0e66a5f0a6ff1368670fefa287a13f541eb633a386a1a9cc7046b comet_buy_collateral
  L1 0xa4946ede45d0c6f06a0f5ce92c9ad3b4751452d2fe0e25010783bcab57a67e41 morpho_blue_liquidate
  L1 0xd5b01f148b35d6069b626af105bf8881bc2e30ee1ce3de4630903abab0ba8580 morpho_preliquidate
  L1 0xb137b989b9fd54b984273db8f16364f52f383aaca56076a320c1896e9fc2dad9 morpho_midnight_liquidate
  L1 0x8246cc71ab01533b5bebc672a636df812f10637ad720797319d5741d5ebb3962 euler_v2_liquidate
  L1 0x85258d09e1e4ef299ff3fc11e74af99563f022d21f3f940db982229dc2a3358c sky_dog_bark
  L2 0x05e309fd6ce72f2ab888a20056bb4210df08daed86f21f95053deb19964d86b1 sky_clipper_take
  L1 0x2a1f12d996f530f89d8038aa293f9fde81cac44b6dfd6225e3358d09b78a4a37 aave_v4_liquidation_call
  topic0 equal to prior-2025-1010/deepen.py for 3 events: True
== entries: fixed 76 ; factory sets [('euler_v2_vaults', 915), ('morpho_preliquidation', 122)] ; emitter addresses total 1113
  narrow L1: entries 3, emitter addresses 3, protocols ['Aave V3', 'Compound III']
  narrow L2: entries 2, emitter addresses 2, protocols ['Compound III']
  broad  L1: entries 34, emitter addresses 1069, protocols ['Aave V2', 'Aave V3', 'Aave V4', 'Compound III', 'Euler v2', 'Morpho', 'Sky (Maker)', 'SparkLend (Aave V3 fork)']
  broad  L2: entries 50, emitter addresses 50, protocols ['Compound III', 'Sky (Maker)']
  narrow L1 ids: ['aave_v3_core', 'compound_v3_usdc', 'compound_v3_usdt']
  onchain_check results: {'pass': 78, 'fail': 0} ; primary ABI check failed and replaced by fallback: ['morpho_blue']
== pending scope decision (not in broad): 0 []
```

`--abi` 출력 (범위 결정 전 실행. 대상 76건은 지금의 `entries` 76건과 같은 주소다):

```text
== Blockscout ABI check: contracts 76 failed ['morpho_blue']
(morpho_blue는 §1의 로그 확인으로 대체)
```

팩토리 열거와 JSON 생성에 쓴 스크립트(`verify.py`, `check.py`, `enumerate_factories.py`, `build.py`)와 응답 원본은 Git에서 제외한 `data/raw/g2-allowlist/`에 있다.
