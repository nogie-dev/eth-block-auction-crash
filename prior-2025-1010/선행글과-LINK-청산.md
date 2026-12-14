# 411 ETH 블록을 열어보니, LINK 담보가 보였다

2026년 12월 14일 · Decipher 기고용 근거 자료

**추천 질문**　2025년 10월 10일 급락 때 411.53 ETH 입찰이 채택된 블록에서 어떤 거래가 블록 수수료 수취 주소에 가장 많은 ETH를 보냈을까?

## 어디까지 이미 나왔나

| 공개 자료 | 이미 다룬 내용 | 이번 글과의 관계 |
|---|---|---|
| Decipher, [MEV-Boost & Censorship](https://medium.com/p/a0bf00b6f1fe) | 릴레이와 블록 생산 구조, 검열 문제 | 입문 설명을 줄이고 이 글로 연결할 수 있다. 기존에 조사한 2020~2025년 태그 RSS 표본에서 이 블록에 관한 기고는 확인하지 못했다. |
| Data Always, [The Influence of CeFi-DeFi Arbitrage on MEV-Boost Auction Bid Profiles](https://ethresear.ch/t/17258), 2023 | 바이낸스 ETH/USDT 1초봉을 12초 슬롯에 맞춰 고변동성 슬롯과 입찰 양상을 분석했다. 다른 ERC-20의 역할을 후속 질문으로 남겼다. | 변동성에 따른 입찰가 변화라는 연구 질문이 직접 겹친다. 이번 블록의 LINK 담보는 이 질문에 대한 사례다. |
| [Who Wins Ethereum Block Building Auctions and Why?](https://doi.org/10.4230/LIPIcs.AFT.2024.22), AFT 2024 | 블록 경매 승리 요인과 주문 흐름의 역할 | 사후 최고 입찰과 실제 채택 블록을 구분할 배경이다. |
| Aave, [How Aave Liquidations Perform Under Volatile Conditions](https://aave.com/blog/historical-liquidations) | 2025년 10월 10일 하루 2억 5천만 달러 넘는 청산을 다뤘다. | 이 수치는 하루 전체의 프로토콜 통계다. 특정 블록의 ETH 지급액과 직접 비교할 수 없다. |
| Greenfield, [The State of Ethereum Block Building since 2024, Part I](https://greenfieldcapital.com/2026/08/06/the-state-of-ethereum-block-building-since-2024-part-i-the-demand-side-orderflow-and-the-priority-fee-landscape-2/), 2026 | 우선순위 수수료의 급등 사례로 10월 10일을 언급했다. | 이번 사례에서 가스 우선순위 수수료와 별도의 직접 송금을 구분하는 이유다. |

영문·국문 웹 검색, OpenAlex, Ethereum Research, Flashbots 포럼, 기존 Decipher 표본에서 날짜, 블록 번호, 입찰가, 청산과 MEV를 조합해 검색했다. 일부 검색은 호출 제한을 받았다. 이 블록의 입찰 시각, 직접 입금, LINK 담보를 모두 대조한 글을 찾지 못했다. X 게시물, 유료 보고서, 검색에 잡히지 않은 글까지 포함한 최초성 주장은 보류한다.

## 100개 블록에서 한 블록으로

[기존 입찰 분석](사례분석.md)의 UTC 21:10~21:30 구간에 포함된 정규 블록 100개를 대상으로 공개 이벤트를 추가 집계했다. 이 중 입찰가를 식별한 92개에서 최고가였던 [#23,549,975](https://eth.blockscout.com/block/23549975)를 선택했다. 큰 입찰을 보고 고른 극단 사례다.

![LINK와 블록 입금 구성](link.png)

- 바이낸스 당일 현물 저가가 처음 찍힌 초는 BTC 21:20:11, ETH 21:20:25, LINK 21:21:32였다. 411.53 ETH 블록의 슬롯 시작은 21:21:23이다. LINK는 21:10 시가 19.61 USDT에서 7.90 USDT까지 59.7% 하락했다. 거래소의 저가는 프로토콜이 사용한 오라클 가격이 아니다. 특히 LINK 저점은 슬롯 시작보다 9초 뒤여서 그 저점이 이 블록의 원인일 수 없다.
- Aave V3 Ethereum Core의 LiquidationCall 또는 Compound III USDC·USDT의 AbsorbDebt가 있는 거래를 해시로 중복 제거하면 100개 블록에서 524건이었다. 대상 블록은 31건으로 공동 최다였다.
- Aave의 담보가 LINK이거나 Compound의 BuyCollateral에서 매입한 자산이 LINK인 거래는 45개 블록에 123건이었다. 대상 블록의 11건이 가장 많았고 두 번째는 8건이었다. 대상 블록의 11건은 모두 같은 거래에 위 청산 이벤트도 있었다. Compound의 재고 매입은 개별 차주의 담보와 일대일 대응한다고 보지 않았다.
- 대상 블록의 거래 72건과 내부 호출 기록 223개를 확인했다. 직접 입금한 거래 43건 모두 같은 실행 컨트랙트에서 블록 수수료 수취 주소로 ETH를 보냈다. 계약 주소 하나가 법인 하나나 독립적인 입찰자 하나를 의미하지는 않는다.

### 411.53 ETH와 483.59 ETH는 어떻게 다른가

| 항목 | ETH | 확인 방법 |
|---|---:|---|
| 블록 수수료 수취 주소로 들어온 직접 입금 43건 | 483.589388 | 성공한 내부 ETH 송금의 수취 주소를 블록 헤더와 대조 |
| 그중 청산 이벤트가 함께 있는 31건 | 444.880779 | 위 43건의 92.00%. 거래 단위로 집계 |
| 그중 LINK 담보 청산·매입 11건 | 358.082507 | 위 43건의 74.05%. Aave 8건과 Compound 3건 |
| 우선순위 수수료 | 0.092013 | 72건의 실제 가스 사용량과 가스 가격에서 재계산 |
| 제안자 측으로 지급한 금액 | 411.531438 | 마지막 거래 및 중간 계약의 전달액과 Xatu에 기록된 수취 주소·금액이 wei 단위로 일치 |
| 지급 거래의 가스비 | 0.002728 | 마지막 거래의 실제 가스 사용량과 가스 가격 |

직접 입금에 우선순위 수수료를 더해 지급액과 지급 가스비를 빼면 이 주소의 위 항목 기준 순유입은 약 72.147234 ETH다. 장외 약정, 환급, 다른 주소와 비용을 모두 확인할 수 없으므로 빌더 순이익으로 표기하지 않는다. 444.88과 358.08은 중첩되는 부분집합이다. 한 거래에 스왑과 청산이 공존하므로 해당 지급액 전부를 청산 이익으로 귀속할 수도 없다.

[첫 거래](https://eth.blockscout.com/tx/0x69f54a696a81566bbae16e1b8a81f66ab7a4b7fc3a01a2b91abe79105c300b51)는 Compound III USDT 시장의 AbsorbDebt와 약 218,078 LINK 매입을 기록했고 199.372 ETH를 보냈다. [두 번째](https://eth.blockscout.com/tx/0x5ea9ad512fedaf967cb05661b98a569a1eacd41f68ae364ddefb919743e745b4)는 Aave V3의 LINK 담보·USDC 부채 청산을 기록했고 92.250 ETH를 보냈다. [마지막 거래](https://eth.blockscout.com/tx/0xd5bf8fbc841e2a918e8d90ea0f93d189561a5f2a07fab0faadf26e4eafdf4abd)는 411.531438495693134164 ETH를 제안자 측에 전달했다.

## 어디서 수집을 멈출까

한 블록의 지급 구조를 설명할 자료는 충분하다. 입찰가 411.53 ETH와 50ms 뒤 기록된 423.21 ETH는 서로 다른 빌더 공개키의 입찰이다. 둘 사이의 차익을 대기 전략의 이익이라고 해석할 수 없다. 해당 릴레이가 개별 후보를 실제 노출한 시각과 제안자의 헤더 요청·응답이 있어야 당시 선택지를 판정할 수 있다.

추가 한 가지를 고른다면 같은 구간의 입찰가 상위 10개 블록에서 직접 입금 중 LINK 관련 비중을 비교한다. 10개 중 8개에 LINK 관련 거래가 있었다. 나머지 9개 블록은 Blockscout의 호출 제한으로 내부 송금액을 교차 검증하지 못했다. 현재 74.05%는 한 블록에만 해당한다. 원인 분석을 목표로 한다면 온체인 오라클의 실제 업데이트와 담보 상태를 먼저 검증해야 한다.

## 검산 자료

- [100개 블록](cohort100.csv) · [거래 72건과 직접 입금](payments72.csv) · [세 자산 1초봉 20분](prices1s.csv) · [Flashbots 220건](flashbots-12775605.csv)
- [Aave 시장·LINK 주소](https://github.com/bgd-labs/aave-address-book/blob/main/src/AaveV3Ethereum.sol) · [Compound USDT](https://github.com/compound-finance/comet/blob/main/deployments/mainnet/usdt/roots.json) · [Compound USDC](https://github.com/compound-finance/comet/blob/main/deployments/mainnet/usdc/roots.json)
- 이 폴더에서 기존 reproduce.py로 같은 캐시에 원본을 준비한 뒤 `python3 deepen.py`로 집계한다. `python3 link_chart.py`로 그림을 만든다. Python 3.12와 DuckDB CLI, 그림은 macOS와 Pillow 환경이다. [재현 코드](deepen.py)에 Binance와 Blockscout 원본 쿼리 및 검증식을 포함했다.
