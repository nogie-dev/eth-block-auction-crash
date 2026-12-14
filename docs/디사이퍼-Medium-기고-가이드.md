# 디사이퍼 미디엄에 어떤 글을 쓸까

[Decipher Media](https://medium.com/decipher-media) · 2020~2025년 발행분 표본 · 2026년 12월 14일 검토

**바로 쓸 글은 블록 관측 시차 분석, 보안 분야에서 필자의 색깔을 보여줄 글은 RPC 포렌식이다.** 독자가 그래프 하나를 해석하고 다른 글에서도 같은 함정을 알아볼 수 있게 만드는 게 첫 글의 목표다.

## 1. 먼저 읽을 글

| 발행 | 원문 | 글에서 배울 점 |
|---|---|---|
| 2020.02 | [\[스테이블코인 시리즈\] 제5편 USDCoin은 어떻게 대표적인 디지털 달러로 성장할 수 있었을까?](https://medium.com/decipher-media/%EC%8A%A4%ED%85%8C%EC%9D%B4%EB%B8%94%EC%BD%94%EC%9D%B8-%EC%8B%9C%EB%A6%AC%EC%A6%88-%EC%A0%9C5%ED%8E%B8-usdcoin%EC%9D%80-%EC%96%B4%EB%96%BB%EA%B2%8C-%EB%8C%80%ED%91%9C%EC%A0%81%EC%9D%B8-%EB%94%94%EC%A7%80%ED%84%B8-%EB%8B%AC%EB%9F%AC%EB%A1%9C-%EC%84%B1%EC%9E%A5%ED%95%A0-%EC%88%98-%EC%9E%88%EC%97%88%EC%9D%84%EA%B9%8C-6f7d53534543) | USDC의 발행 구조를 설명한 다음, 다른 스테이블코인의 가격 이력과 비교해 안정성에 대한 설명을 검토한다. |
| 2021.10 | [블록체인 탈중앙성에 대한 정량적 접근](https://medium.com/decipher-media/%EB%B8%94%EB%A1%9D%EC%B2%B4%EC%9D%B8-%ED%83%88%EC%A4%91%EC%95%99%EC%84%B1%EC%97%90-%EB%8C%80%ED%95%9C-%EC%A0%95%EB%9F%89%EC%A0%81-%EC%A0%91%EA%B7%BC-2648ec00c97f) | 팀의 기존 연구를 바탕으로 탈중앙성을 검열 저항성과 지리적 다양성으로 나누고 비트코인·이더리움에 적용한다. 5천 자 안팎에도 지표 정의, 비교 그림, 해석의 어려움을 담았다. |
| 2022.02 | [DEX에서의 가장 매매 탐지](https://medium.com/decipher-media/dex%EC%97%90%EC%84%9C%EC%9D%98-%EA%B0%80%EC%9E%A5-%EB%A7%A4%EB%A7%A4-%ED%83%90%EC%A7%80-f033a6279fe0) | WWW 2021 논문의 실험과 결과를 풀어 쓴 뒤 모델의 가정에 대한 필자의 이견을 남겼다. 논문 리뷰를 쓸 때 참고할 사례다. |
| 2022.08 | [Account Abstraction & ERC 4337](https://medium.com/decipher-media/account-abstraction-erc-4337-2b8dff6b0a34) | 계정과 서명자를 먼저 분리해 설명한다. 지금 RPC 글을 쓴다면 이 개념을 한 문단으로 짚고 실제 거래에서 무엇을 입증할 수 있는지로 넘어가자. |
| 2023.02 | [\[MEV Series\]#2: MEV-Boost & Censorship](https://medium.com/decipher-media/mev-series-2-mev-boost-censorship-a0bf00b6f1fe) | MEV-Boost의 역할 분담을 짚은 뒤 검열 문제와 대응책을 각각의 주체에 맞춰 설명한다. 보안 현상을 설명하는 글의 구조로 좋다. |
| 2023.03 | [\[탈중앙화 노드 인프라\] #1: Ankr](https://medium.com/decipher-media/%ED%83%88%EC%A4%91%EC%95%99%ED%99%94-%EB%85%B8%EB%93%9C-%EC%9D%B8%ED%94%84%EB%9D%BC-1-ankr-19f0820cc164) | 중앙화 노드 제공자를 비교 기준으로 두고 Ankr의 설계와 실제 운영에서 중앙화가 남는 곳을 평가한다. |
| 2023.09 | [지갑 페르소나 분석](https://medium.com/decipher-media/%EC%A7%80%EA%B0%91-%ED%8E%98%EB%A5%B4%EC%86%8C%EB%82%98-3e8def4f3c66) | POAP를 표본 선정에 활용한 이유부터 페르소나 분류, 실제 프로토콜에 적용한 결과, Dune 대시보드까지 연결한다. 표본의 한계를 말하는 방식을 참고할 만하다. |
| 2024.01 | [Encrypted mempools (1) — Encrypted mempools의 등장 배경과 구현방법론](https://medium.com/decipher-media/encrypted-mempools-1-encrypted-mempools%EC%9D%98-%EB%93%B1%EC%9E%A5-%EB%B0%B0%EA%B2%BD%EA%B3%BC-%EA%B5%AC%ED%98%84%EB%B0%A9%EB%B2%95%EB%A1%A0-725acb404f0a) | 공개 멤풀의 문제를 먼저 정리하고 TEE, 임계값 암호화, 타임록 퍼즐을 나란히 놓는다. 프로젝트별 평가는 후속 편으로 넘겼다. |
| 2024.03 | [온체인 데이터 실전 분석](https://medium.com/decipher-media/%EC%98%A8%EC%B2%B4%EC%9D%B8-%EB%8D%B0%EC%9D%B4%ED%84%B0-%EC%8B%A4%EC%A0%84-%EB%B6%84%EC%84%9D-71e3adcdcb22) | 이벤트 로그와 트레이스를 포함한 원본 데이터의 의미, 노드 인터페이스, 분석 도구를 연결한 긴 안내서다. |
| 2024.08 | [이더리움 트랜잭션의 의미를 실시간으로 추출해보자!](https://medium.com/decipher-media/%EC%9D%B4%EB%8D%94%EB%A6%AC%EC%9B%80-%ED%8A%B8%EB%9E%9C%EC%9E%AD%EC%85%98%EC%9D%98-%EC%9D%98%EB%AF%B8%EB%A5%BC-%EC%8B%A4%EC%8B%9C%EA%B0%84%EC%9C%BC%EB%A1%9C-%EC%B6%94%EC%B6%9C%ED%95%B4%EB%B3%B4%EC%9E%90-188830b6eb1c) | MoTS 논문의 문제, 설계, 성능 평가를 따라가며 원 논문의 결과와 코드 출처를 밝힌다. 연구 리뷰에 맞는 깊이다. |
| 2025.05 | [MegaETH & Ethereum: Competition or Symbiosis?](https://medium.com/decipher-media/megaeth-ethereum-competition-or-symbiosis-091f78fbfe13) | 아키텍처와 속도를 설명하고, 제목에서 제기한 경쟁과 공생의 문제로 돌아온다. 운영 환경에서 더 검증할 주장도 남긴다. |
| 2025.07 | [LVR Minimization with Uniswap V4 Hook, Dynamic Beta Optimization](https://medium.com/decipher-media/lvr-minimization-with-uniswap-v4-hook-dynamic-beta-optimization-5ccd2e466235) | 영문 사례. 세 가지 풀 설정을 시뮬레이션하고 결과와 가정, 코드 저장소를 함께 제시했다. 아래 한국어 통계에서는 제외했다. |

## 2. 첫 글 기획안

### 같은 이더리움 블록 20만 개를 봤는데 왜 결론이 달라졌을까?

**부제**　아시아와 유럽의 블록 관측 시차를 세 가지 방식으로 계산해 봤다

**독자**　이더리움에서 블록이 전파된다는 것은 알지만 합의 클라이언트와 관측 도구가 어떤 시각을 기록하는지는 모르는 개발자·리서처.

**권장 분량**　공백 포함 7천~1만 자, 핵심 그림·표 4~6개, 재현 코드 링크 1개. 본문에는 계산 논리를 보여 주는 짧은 예시만 싣는다. 이 수치는 편집 제안이다.

**도입 예시**

> 아시아의 노드가 유럽보다 블록을 늦게 받는다면, 각 노드가 그 블록을 체인의 최신 블록으로 선택할 때는 그 차이가 더 벌어질까? 이더리움 메인넷 블록 201,001개를 비교해 봤다. 모든 관측을 합치면 28일 내내 격차가 커졌다. 양쪽에 공통인 합의 클라이언트 두 종류에 같은 비중을 주자 21일은 오히려 줄었다. 블록은 그대로였고, 바뀐 건 어떤 관측에 얼마만큼의 비중을 주느냐였다.

| 순서 | 본문에서 답할 질문 | 보여줄 자료 |
|---|---|---|
| 1 | 블록을 봤다는 말은 어느 순간을 가리킬까? | 가십 검증 통과 알림과 최신 블록 선택 알림을 나란히 표시한 그림 |
| 2 | 같은 블록끼리 어떻게 비교했나? | 슬롯과 블록 루트로 짝지은 예시, 이벤트 시각이 실제 전송 시각과 다른 이유 |
| 3 | 두 지역의 관측 구성은 같았나? | 아시아 2종, 유럽 10~11종. 숫자는 관측된 클라이언트 종류 수다. |
| 4 | 표본을 한 단계씩 바꾸면 어디서 결과가 달라지나? | 전체 합산 → 공통 두 구현만 합산 → 구현별 동일 가중치 그래프 |
| 5 | 방향이 바뀐 날의 차이는 실제로 얼마나 컸나? | 두 추정치의 절댓값이 모두 5ms를 넘는 반대 방향은 9일, 10ms를 넘는 경우는 3일이다. 기준은 민감도 확인용이다. |
| 6 | 더 엄격하게 비교하면 더 정확해질까? | 버전까지 맞추면 103,526개만 남는다. 11월 12~23일이 통째로 빠지는 문제를 설명한다. |

![Xatu 28일간 지역 관측 시차 변화](./Xatu-지역-관측시차-28일.png)

**그림을 읽는 법**　날짜는 연구 자료의 관측 기간인 2026년 11월 3~30일 UTC다. 각 정규 블록에서 두 단계별로 아시아 관측 시각 중앙값에서 유럽 관측 시각 중앙값을 뺀다. 그다음 최신 블록 선택 단계의 격차에서 가십 검증 단계의 격차를 뺀다. 그래프의 한 점은 그 값의 일별 중앙값이다. 개인별·노드별 처리 시간을 뜻하지 않는다.

**결론에서 선을 그을 부분**　이 자료에서 아시아 관측망이 더 늦게 최신 블록 알림을 받았다는 방향은 세 방식 모두 같았다. 달라진 것은 두 관측 단계 사이에서 지역 격차가 더 커졌는지다. 동일 가중치가 전 세계 노드 구성을 대표한다는 근거는 없다. 이 결과만으로 특정 지역의 통신 품질, 클라이언트 우열, 보안 사고의 존재를 판단할 수 없다.

**출처와 재현 자료**　[Xatu 스키마](https://github.com/ethpandaops/xatu-data/blob/master/schema/beacon_api_.md) · [Beacon API 이벤트](https://github.com/ethereum/beacon-APIs/blob/master/apis/eventstream/index.yaml) · [ProbeLab의 선행 분석](https://ethresear.ch/t/19982) · [4주 집계](./Xatu-4주-관측결과.csv) · [재현 스크립트](./Xatu-4주-재현.py)

## 3. 보안 주제를 먼저 쓰고 싶다면

### 지갑에는 전송 실패, 블록에는 성공. RPC 로그로 어디까지 알 수 있을까?

**첫 장면**　지갑에서 송금을 눌렀는데 응답을 받기 전에 연결이 끊겼다. 사용자는 같은 거래를 다시 제출했다. RPC에는 요청이 두 번 남았고 체인에는 거래가 한 번 포함됐다. 운영자는 어느 요청이 블록 포함에 기여했는지 알 수 있을까?

이 장면은 제안한 실험 시나리오다. 본인 테스트 지갑으로 확인하기 전까지 실측 결과로 쓰지 않는다. 같은 서명 데이터를 재제출하는 경우와 새로 서명해 거래를 만드는 경우도 구분한다.

| 테스트 사례 | 증거로 확인할 사실 | 섣불리 단정하기 쉬운 내용 |
|---|---|---|
| 응답을 받지 못했지만 나중에 포함됨 | 앱이 본 상태와 체인에서 확인한 거래 결과 | 화면의 오류가 곧 거래 실패라는 판단 |
| 같은 서명 거래를 두 경로로 제출 | 두 제출 기록과 하나의 거래 해시 | 실제로 블록에 포함시킨 경로 |
| 서명한 거래를 다른 장치에서 제출 | 외부 거래의 서명 주소와 별도의 제출 기록 | 접속자와 서명자가 같은 사람이라는 판단 |
| 거래가 포함됐지만 실행 실패 | 영수증의 블록 정보와 실행 상태 | 블록에 들어간 거래는 모두 의도대로 실행됐다는 판단 |

**권장 수준**　6천~9천 자 내외. 처음 세 가지 사례만 제대로 재현해도 충분하다. 한 사례는 지갑 표시·RPC 응답·영수증을 나란히 보여주고, 마지막에는 운영자가 단정해도 되는 사실과 판단을 보류할 사실을 표로 남긴다. 합성 접속 정보나 실험용 장치 표기만으로 설명할 수 있다. ERC-4337에서는 번들러가 제출한 외부 거래와 개별 UserOperation 결과가 어떻게 달라지는지 후속 편으로 분리한다.

**같이 볼 자료**　[기존 RPC 포렌식 실험 설계](./Ethereum-RPC-보안연구-후보.md) · [이더리움 JSON-RPC 명세](https://ethereum.org/en/developers/docs/apis/json-rpc/#eth_gettransactionreceipt) · [ERC-4337](https://eips.ethereum.org/EIPS/eip-4337)

## 4. 세 번째 선택지

**RPC를 바꾸면 왜 같은 거래가 다시 대기 중으로 보일 수 있을까?**　Geth blsync와 Lighthouse에서 safe 블록을 정하는 기준을 소스 두 곳으로 설명하고, 동일 블록에 대해 관측 상태가 달라지는 가상 예시를 붙이는 5천~7천 자 기술 해설로 적합하다. 실제 지갑에 그런 표시가 나타났다고 주장하려면 그 앱이 safe 태그를 사용하는지와 화면 상태 변화를 직접 확인해야 한다. [Geth v1.17.11](https://github.com/ethereum/go-ethereum/blob/v1.17.11/beacon/blsync/engineclient.go#L154-L159) · [Lighthouse v8.3.3](https://github.com/sigp/lighthouse/blob/v8.3.3/beacon_node/execution_layer/src/lib.rs#L1598-L1602)

## 5. 표본과 한계

디사이퍼 [공식 홈페이지](https://decipher.ac/ko)가 연결하는 Medium 발행처의 공개 태그 RSS를 사용했다. [이더리움](https://medium.com/feed/decipher-media/tagged/ethereum), [보안](https://medium.com/feed/decipher-media/tagged/security), [온체인](https://medium.com/feed/decipher-media/tagged/onchain), [스테이블코인](https://medium.com/feed/decipher-media/tagged/스테이블코인) 등이 포함된다. 연도별 아카이브에 직접 접근하지 못했고, 태그마다 최근 글 위주로 노출되므로 발행처 전체에 대한 전수조사가 아니다.

발행일은 한국 시간으로 분류했다. 2020~2025년 글을 게시물 ID로 중복 제거한 결과 98편이었다. 문단과 목록 텍스트에서 한글 음절 비중이 10%를 넘은 89편 중 공지·협약·행사 및 세션 후기 8편을 제외했다. 81편은 본문 구조와 분량을 비교했고, 상단에 선정한 12편은 영문 사례 한 편을 포함해 논지와 분석 방식을 별도로 살폈다.

분량은 RSS 문단과 목록에서 중복과 정형화된 끝 문구, 단독 URL을 제외하고 공백을 정리한 글자 수다. 저자 소개·참고문헌 일부가 포함될 수 있고 소제목·별도 코드 블록·그림 설명은 빠진다. 그림 수는 RSS에서 이미지가 있는 figure 요소를 셌다. 표지와 장식 이미지도 포함될 수 있다. 코드 블록 유무로 실제 코딩 여부를 판단할 수 없다.

| 발행 연도 | 글 수 | 본문 길이 중앙값 | 이미지 수 중앙값 |
|---|---:|---:|---:|
| 2020 | 2 | 8,356자 | 6.5 |
| 2021 | 9 | 4,666자 | 6 |
| 2022 | 10 | 7,958자 | 12 |
| 2023 | 28 | 9,690자 | 12 |
| 2024 | 22 | 12,398자 | 15 |
| 2025 | 10 | 21,204자 | 24.5 |
| 합계 | 81 | 9,069자 | 12 |

표본 전체의 본문 길이 중간 50%는 약 6,640~16,624자다. 2020년은 단일 시리즈 두 편뿐이고 2025년은 장문이 많다. 연도별 분량 규정이나 독자 선호, 조회 수 추세를 추정할 수 없다.

## 부록. 한국어 표본 원문 81편

### 2020년

- 02-15　[\[스테이블코인 시리즈\] 제4편 테더(Tether), 비트코인 보다 더 많이 거래되는 스테이블코인!](https://medium.com/decipher-media/%EC%8A%A4%ED%85%8C%EC%9D%B4%EB%B8%94%EC%BD%94%EC%9D%B8-%EC%8B%9C%EB%A6%AC%EC%A6%88-%EC%A0%9C4%ED%8E%B8-%ED%85%8C%EB%8D%94-tether-%EB%B9%84%ED%8A%B8%EC%BD%94%EC%9D%B8-%EB%B3%B4%EB%8B%A4-%EB%8D%94-%EB%A7%8E%EC%9D%B4-%EA%B1%B0%EB%9E%98%EB%90%98%EB%8A%94-%EC%8A%A4%ED%85%8C%EC%9D%B4%EB%B8%94%EC%BD%94%EC%9D%B8-9fbeb1c9a21b) · 6,976자
- 02-22　[\[스테이블코인 시리즈\] 제5편 USDCoin은 어떻게 대표적인 디지털 달러로 성장할 수 있었을까?](https://medium.com/decipher-media/%EC%8A%A4%ED%85%8C%EC%9D%B4%EB%B8%94%EC%BD%94%EC%9D%B8-%EC%8B%9C%EB%A6%AC%EC%A6%88-%EC%A0%9C5%ED%8E%B8-usdcoin%EC%9D%80-%EC%96%B4%EB%96%BB%EA%B2%8C-%EB%8C%80%ED%91%9C%EC%A0%81%EC%9D%B8-%EB%94%94%EC%A7%80%ED%84%B8-%EB%8B%AC%EB%9F%AC%EB%A1%9C-%EC%84%B1%EC%9E%A5%ED%95%A0-%EC%88%98-%EC%9E%88%EC%97%88%EC%9D%84%EA%B9%8C-6f7d53534543) · 9,737자

### 2021년

- 06-04　[\[Compound series\] 1. 컴파운드 톺아보기](https://medium.com/decipher-media/compound-series-1-%EC%BB%B4%ED%8C%8C%EC%9A%B4%EB%93%9C-%ED%86%BA%EC%95%84%EB%B3%B4%EA%B8%B0-66cbe28df4c0) · 6,670자
- 06-17　[\[Compound series\] 2. 컴파운드 로직 분석 — 예금, 출금](https://medium.com/decipher-media/compound-series-2-1-%EC%BB%B4%ED%8C%8C%EC%9A%B4%EB%93%9C-%EB%A1%9C%EC%A7%81-%EB%B6%84%EC%84%9D-%EC%98%88%EA%B8%88-%EC%B6%9C%EA%B8%88-c5dfbea2e0a7) · 8,518자
- 06-26　[\[Compound Series\] 사용자 계좌 유동성 검사](https://medium.com/decipher-media/compound-series-%EC%B6%9C%EA%B8%88-%EB%8C%80%EC%B6%9C%EC%9D%84-%EC%9C%84%ED%95%9C-%EC%82%AC%EC%9A%A9%EC%9E%90-%EC%9C%A0%EB%8F%99%EC%84%B1-%EA%B2%80%EC%82%AC-%EC%84%A4%EB%AA%85-2f38c31ba9b6) · 3,952자
- 07-04　[\[Compound Series\] 3. 컴파운드 로직 분석 — 대출, 상환](https://medium.com/decipher-media/compound-series-2-2-%EC%BB%B4%ED%8C%8C%EC%9A%B4%EB%93%9C-%EB%A1%9C%EC%A7%81-%EB%B6%84%EC%84%9D-%EB%8C%80%EC%B6%9C-%EC%83%81%ED%99%98-b2ddbdaadeb6) · 6,267자
- 10-08　[Polkadot 합의 파트 4: 보안](https://medium.com/decipher-media/polkadot-%ED%95%A9%EC%9D%98-%ED%8C%8C%ED%8A%B8-4-%EB%B3%B4%EC%95%88-4079c8684e4) · 4,666자
- 10-08　[Polkadot 합의 파트 3: BABE](https://medium.com/decipher-media/polkadot-%ED%95%A9%EC%9D%98-%ED%8C%8C%ED%8A%B8-3-babe-d2057f53fb4) · 3,069자
- 10-08　[Polkadot 합의 파트 1: 도입](https://medium.com/decipher-media/polkadot-%ED%95%A9%EC%9D%98-%ED%8C%8C%ED%8A%B8-1-%EB%8F%84%EC%9E%85-47f319aed0bf) · 2,382자
- 10-08　[블록체인 탈중앙성에 대한 정량적 접근](https://medium.com/decipher-media/%EB%B8%94%EB%A1%9D%EC%B2%B4%EC%9D%B8-%ED%83%88%EC%A4%91%EC%95%99%EC%84%B1%EC%97%90-%EB%8C%80%ED%95%9C-%EC%A0%95%EB%9F%89%EC%A0%81-%EC%A0%91%EA%B7%BC-2648ec00c97f) · 4,655자
- 10-09　[스테이블 코인 설계 시 고려해야 할 다섯 가지 속성](https://medium.com/decipher-media/%EC%8A%A4%ED%85%8C%EC%9D%B4%EB%B8%94-%EC%BD%94%EC%9D%B8-%EC%84%A4%EA%B3%84-%EC%8B%9C-%EA%B3%A0%EB%A0%A4%ED%95%B4%EC%95%BC-%ED%95%A0-%EB%8B%A4%EC%84%AF-%EA%B0%80%EC%A7%80-%EC%86%8D%EC%84%B1-f8fc17ae2c96) · 4,830자

### 2022년

- 01-08　[과담보 스테이블코인과 Sound Money: MakerDAO 분석](https://medium.com/decipher-media/%EA%B3%BC%EB%8B%B4%EB%B3%B4-%EC%8A%A4%ED%85%8C%EC%9D%B4%EB%B8%94%EC%BD%94%EC%9D%B8%EA%B3%BC-sound-money-makerdao-%EB%B6%84%EC%84%9D-2699d52d1f7d) · 23,797자
- 02-14　[DEX에서의 가장 매매 탐지](https://medium.com/decipher-media/dex%EC%97%90%EC%84%9C%EC%9D%98-%EA%B0%80%EC%9E%A5-%EB%A7%A4%EB%A7%A4-%ED%83%90%EC%A7%80-f033a6279fe0) · 6,223자
- 02-21　[\[Cross-Layer Series\] Standardising Cross-Domain Asset Transfer](https://medium.com/decipher-media/cross-layer-series-standardising-cross-domain-asset-transfer-7b1f6a90261c) · 4,434자
- 03-01　[\[Bridge Series\] 1. Introduction](https://medium.com/decipher-media/bridge-series-1-introduction-479ea888f8c7) · 8,605자
- 03-04　[\[Aave Series\]AAVE의 로직 분석 (예금, 인출)](https://medium.com/decipher-media/aave-series-aave%EC%9D%98-%EB%A1%9C%EC%A7%81-%EB%B6%84%EC%84%9D-%EC%98%88%EA%B8%88-%EC%9D%B8%EC%B6%9C-1dc0f687990b) · 2,950자
- 03-04　[\[DEX Series\] 4. MEV](https://medium.com/decipher-media/dex-series-4-mev-54e3c149ebd5) · 8,725자
- 04-22　[토르체인(THORChain): 멀티체인 유동성 프로토콜](https://medium.com/decipher-media/%ED%86%A0%EB%A5%B4%EC%B2%B4%EC%9D%B8-thorchain-%EB%A9%80%ED%8B%B0%EC%B2%B4%EC%9D%B8-%EC%9C%A0%EB%8F%99%EC%84%B1-%ED%94%84%EB%A1%9C%ED%86%A0%EC%BD%9C-d396f9e4ef57) · 7,580자
- 08-27　[Account Abstraction & ERC 4337](https://medium.com/decipher-media/account-abstraction-erc-4337-2b8dff6b0a34) · 7,445자
- 08-27　[\[Celestia Series\] 4. Celestia의 사용 예시](https://medium.com/decipher-media/celestia-series-4-celestia%EC%9D%98-%EC%82%AC%EC%9A%A9-%EC%98%88%EC%8B%9C-62f848158d67) · 8,337자
- 08-29　[\[KYVE series\] #01 Arweave와 KYVE의 개요 & Data availability](https://medium.com/decipher-media/kyve-series-01-arweave%EC%99%80-kyve%EC%9D%98-%EA%B0%9C%EC%9A%94-data-availability-ad6ecc675195) · 10,595자

### 2023년

- 02-13　[\[MEV Series\]#1: Overview of MEV and Strategies to Reduce the Negative Impacts of MEV](https://medium.com/decipher-media/mev-series-1-overview-of-mev-and-strategies-to-reduce-the-negative-impacts-of-mev-247294dcb693) · 10,225자
- 02-13　[\[MEV Series\]#2: MEV-Boost & Censorship](https://medium.com/decipher-media/mev-series-2-mev-boost-censorship-a0bf00b6f1fe) · 16,624자
- 02-23　[블록체인에서의 난수 생성](https://medium.com/decipher-media/%EB%B8%94%EB%A1%9D%EC%B2%B4%EC%9D%B8%EC%97%90%EC%84%9C%EC%9D%98-%EB%82%9C%EC%88%98-%EC%83%9D%EC%84%B1-f087c675699) · 9,156자
- 03-01　[\[탈중앙화 노드 인프라\] #1: Ankr](https://medium.com/decipher-media/%ED%83%88%EC%A4%91%EC%95%99%ED%99%94-%EB%85%B8%EB%93%9C-%EC%9D%B8%ED%94%84%EB%9D%BC-1-ankr-19f0820cc164) · 7,637자
- 03-01　[\[Hacking Series\] #02 Unsafe delegateCall](https://medium.com/decipher-media/hacking-series-02-unsafe-delegatecall-81463179a88c) · 7,067자
- 03-01　[\[Hacking Series\] #01 Intro](https://medium.com/decipher-media/hacking-series-01-intro-198e28fc0348) · 2,236자
- 03-01　[\[ZK-STARK series\] #04 Application](https://medium.com/decipher-media/about-zk-series-04-application-92fdd3b35133) · 14,763자
- 03-16　[\[검열 시리즈\] #2 이더리움 검열](https://medium.com/decipher-media/%EA%B2%80%EC%97%B4-%EC%8B%9C%EB%A6%AC%EC%A6%88-2-%EC%9D%B4%EB%8D%94%EB%A6%AC%EC%9B%80-%EA%B2%80%EC%97%B4-89a763125bd8) · 4,076자
- 05-13　[입문자를 위한 영지식 증명 — 2편](https://medium.com/decipher-media/%EC%9E%85%EB%AC%B8%EC%9E%90%EB%A5%BC-%EC%9C%84%ED%95%9C-%EC%98%81%EC%A7%80%EC%8B%9D-%EC%A6%9D%EB%AA%85-2%ED%8E%B8-f0e548b8986f) · 19,716자
- 05-13　[입문자를 위한 영지식 증명 — 1편](https://medium.com/decipher-media/%EC%9E%85%EB%AC%B8%EC%9E%90%EB%A5%BC-%EC%9C%84%ED%95%9C-%EC%98%81%EC%A7%80%EC%8B%9D-%EC%A6%9D%EB%AA%85-1%ED%8E%B8-f2c9787deb85) · 10,793자
- 06-17　[\[암호경제적 보안 시리즈\] — 2. Shared Security](https://medium.com/decipher-media/%EC%95%94%ED%98%B8%EA%B2%BD%EC%A0%9C%EC%A0%81-%EB%B3%B4%EC%95%88-%EC%8B%9C%EB%A6%AC%EC%A6%88-2-shared-security-786a90f5bdd) · 21,514자
- 07-29　[LayerZero A to Z — 1부: 크로스체인 메세징과 레이어제로](https://medium.com/decipher-media/layerzero-a-to-z-1%EB%B6%80-%ED%81%AC%EB%A1%9C%EC%8A%A4%EC%B2%B4%EC%9D%B8-%EB%A9%94%EC%84%B8%EC%A7%95%EA%B3%BC-%EB%A0%88%EC%9D%B4%EC%96%B4%EC%A0%9C%EB%A1%9C-c5a7d387de72) · 12,305자
- 08-24　[\[ve(3,3)\] — 2. Rethinking ve(3,3)](https://medium.com/decipher-media/ve-3-3-2-rethinking-ve-3-3-8241c1e06c12) · 10,786자
- 09-06　[지갑 페르소나 분석](https://medium.com/decipher-media/%EC%A7%80%EA%B0%91-%ED%8E%98%EB%A5%B4%EC%86%8C%EB%82%98-3e8def4f3c66) · 6,054자
- 09-07　[UX Framework for Wallet #3 (Be UXer Team)](https://medium.com/decipher-media/ux-framework-for-wallet-3-be-uxer-team-7dee42f34e07) · 7,582자
- 09-08　[Decentralized Exchange Research Framework](https://medium.com/decipher-media/decentralized-exchange-research-framework-34381af3c3db) · 8,208자
- 09-10　[\[비트코인과 어색해요 시리즈\] #3. 새로운 비트코인 레이어 2, Ark](https://medium.com/decipher-media/%EB%B9%84%ED%8A%B8%EC%BD%94%EC%9D%B8%EA%B3%BC-%EC%96%B4%EC%83%89%ED%95%B4%EC%9A%94-%EC%8B%9C%EB%A6%AC%EC%A6%88-3-%EC%83%88%EB%A1%9C%EC%9A%B4-%EB%B9%84%ED%8A%B8%EC%BD%94%EC%9D%B8-%EB%A0%88%EC%9D%B4%EC%96%B4-2-ark-b66b9adcdc0a) · 7,870자
- 09-12　[적용 및 결론](https://medium.com/decipher-media/%EC%A0%81%EC%9A%A9-%EB%B0%8F-%EA%B2%B0%EB%A1%A0-ff057a09afb5) · 3,909자
- 09-12　[원자재로 본 토큰 이코노믹스 제언](https://medium.com/decipher-media/%EC%9B%90%EC%9E%90%EC%9E%AC%EB%A1%9C-%EB%B3%B8-%ED%86%A0%ED%81%B0-%EC%9D%B4%EC%BD%94%EB%85%B8%EB%AF%B9%EC%8A%A4-%EC%A0%9C%EC%96%B8-1169f9e1f70e) · 4,995자
- 09-12　[주식으로 본 토큰 이코노믹스 제언](https://medium.com/decipher-media/%EC%A3%BC%EC%8B%9D%EC%9C%BC%EB%A1%9C-%EB%B3%B8-%ED%86%A0%ED%81%B0-%EC%9D%B4%EC%BD%94%EB%85%B8%EB%AF%B9%EC%8A%A4-%EC%A0%9C%EC%96%B8-54896f19d818) · 1,920자
- 09-12　[가버넌스(PEF) 모델로 본 토큰 이코노믹스 제언](https://medium.com/decipher-media/%EA%B0%80%EB%B2%84%EB%84%8C%EC%8A%A4-pef-%EB%AA%A8%EB%8D%B8%EB%A1%9C-%EB%B3%B8-%ED%86%A0%ED%81%B0-%EC%9D%B4%EC%BD%94%EB%85%B8%EB%AF%B9%EC%8A%A4-%EC%A0%9C%EC%96%B8-3be477d030d4) · 18,231자
- 09-22　[Uniswap V4 Deep Dive &#124; 2 — Uniswap V4의 현 상황과 전망](https://medium.com/decipher-media/uniswap-v4-deep-dive-2-uniswap-v4%EC%9D%98-%ED%98%84-%EC%83%81%ED%99%A9%EA%B3%BC-%EC%A0%84%EB%A7%9D-7205d4bcdabb) · 13,786자
- 09-22　[Uniswap V4 Deep Dive &#124; 1 — 코드를 통해 알아보는 V4](https://medium.com/decipher-media/uniswap-v4-deep-dive-1-%EC%BD%94%EB%93%9C%EB%A5%BC-%ED%86%B5%ED%95%B4-%EC%95%8C%EC%95%84%EB%B3%B4%EB%8A%94-v4-2881fa0358aa) · 16,021자
- 11-25　[\[탈중앙화 시퀀서 시리즈\] #3. 공유 시퀀서 (Shared Sequencers)](https://medium.com/decipher-media/%ED%83%88%EC%A4%91%EC%95%99%ED%99%94-%EC%8B%9C%ED%80%80%EC%84%9C-%EC%8B%9C%EB%A6%AC%EC%A6%88-3-%EA%B3%B5%EC%9C%A0-%EC%8B%9C%ED%80%80%EC%84%9C-shared-sequencers-59c2fc7288dd) · 4,422자
- 11-25　[\[탈중앙화 시퀀서 시리즈\] #1. 탈중앙화 시퀀서의 필요성 및 구성요소](https://medium.com/decipher-media/%ED%83%88%EC%A4%91%EC%95%99%ED%99%94-%EC%8B%9C%ED%80%80%EC%84%9C-%EC%8B%9C%EB%A6%AC%EC%A6%88-1-%ED%83%88%EC%A4%91%EC%95%99%ED%99%94-%EC%8B%9C%ED%80%80%EC%84%9C%EC%9D%98-%ED%95%84%EC%9A%94%EC%84%B1-%EB%B0%8F-%EA%B5%AC%EC%84%B1%EC%9A%94%EC%86%8C-910e00dc84d6) · 7,736자
- 12-04　[Demystifying ERC-6900](https://medium.com/decipher-media/demystifying-erc-6900-fe30c8061979) · 15,876자
- 12-11　[미래의 은행 — 1부](https://medium.com/decipher-media/%EB%AF%B8%EB%9E%98%EC%9D%98-%EC%9D%80%ED%96%89-1%EB%B6%80-8c8496ff67b5) · 19,101자
- 12-12　[카지노 비즈니스 모델](https://medium.com/decipher-media/%EC%B9%B4%EC%A7%80%EB%85%B8-%EB%B9%84%EC%A6%88%EB%8B%88%EC%8A%A4-%EB%AA%A8%EB%8D%B8-b7dcdc61aaaa) · 26,082자

### 2024년

- 01-07　[Encrypted mempools (2) — 프로젝트 분석](https://medium.com/decipher-media/encrypted-mempools-2-%ED%94%84%EB%A1%9C%EC%A0%9D%ED%8A%B8-%EB%B6%84%EC%84%9D-e6e7273b6423) · 21,656자
- 01-07　[Encrypted mempools (1) — Encrypted mempools의 등장 배경과 구현방법론](https://medium.com/decipher-media/encrypted-mempools-1-encrypted-mempools%EC%9D%98-%EB%93%B1%EC%9E%A5-%EB%B0%B0%EA%B2%BD%EA%B3%BC-%EA%B5%AC%ED%98%84%EB%B0%A9%EB%B2%95%EB%A1%A0-725acb404f0a) · 10,052자
- 01-19　[Proto-Danksharding 톺아보기 (상)](https://medium.com/decipher-media/proto-danksharding-%ED%86%BA%EC%95%84%EB%B3%B4%EA%B8%B0-%EC%83%81-54f9f5d29e43) · 8,749자
- 01-19　[Proto-Danksharding 톺아보기 (하)](https://medium.com/decipher-media/proto-danksharding-2-67cc6fc942c8) · 6,640자
- 03-06　[온체인 데이터 실전 분석](https://medium.com/decipher-media/%EC%98%A8%EC%B2%B4%EC%9D%B8-%EB%8D%B0%EC%9D%B4%ED%84%B0-%EC%8B%A4%EC%A0%84-%EB%B6%84%EC%84%9D-71e3adcdcb22) · 22,837자
- 03-20　[Layer 2, a Hub of Layer 3s](https://medium.com/decipher-media/layer-2-a-hub-of-layer-3s-d83c4c1c7c3a) · 14,371자
- 03-29　[Deep dive into zkEVM](https://medium.com/decipher-media/deep-dive-into-zkevm-f8b74e586ede) · 7,470자
- 04-07　[RWA 실물이 더 예쁜가요? 4편 — 수익 창출 사례](https://medium.com/decipher-media/rwa-%EC%8B%A4%EB%AC%BC%EC%9D%B4-%EB%8D%94-%EC%98%88%EC%81%9C%EA%B0%80%EC%9A%94-4%ED%8E%B8-%EC%88%98%EC%9D%B5-%EC%B0%BD%EC%B6%9C-%EC%82%AC%EB%A1%80-2ba51872dd48) · 5,656자
- 04-07　[RWA 실물이 더 예쁜가요? 2편-본질적 가치](https://medium.com/decipher-media/rwa-%EC%8B%A4%EB%AC%BC%EC%9D%B4-%EB%8D%94-%EC%98%88%EC%81%9C%EA%B0%80%EC%9A%94-2%ED%8E%B8-%EB%B3%B8%EC%A7%88%EC%A0%81-%EA%B0%80%EC%B9%98-7d1865e0f292) · 2,907자
- 04-07　[RWA 실물이 더 예쁜가요? 1편 — RWA정의](https://medium.com/decipher-media/rwa-%EC%8B%A4%EB%AC%BC%EC%9D%B4-%EB%8D%94-%EC%98%88%EC%81%9C%EA%B0%80%EC%9A%94-1%ED%8E%B8-rwa%EC%A0%95%EC%9D%98-283e3a8c010f) · 7,381자
- 04-08　[Ordinals NFT 톺아보기](https://medium.com/decipher-media/ordinals-nft-%ED%86%BA%EC%95%84%EB%B3%B4%EA%B8%B0-ea5e351b1cc2) · 27,846자
- 05-08　[리스테이킹 나락퀴즈쇼 EigenLayer VS AVS VS LRT](https://medium.com/decipher-media/%EB%A6%AC%EC%8A%A4%ED%85%8C%EC%9D%B4%ED%82%B9-%EB%82%98%EB%9D%BD%ED%80%B4%EC%A6%88%EC%87%BC-eigenlayer-vs-avs-vs-lrt-f9754d66de67) · 22,354자
- 07-08　[BitVM: Smarter Bitcoin Smarter (상)](https://medium.com/decipher-media/bitvm-smarter-bitcoin-smarter-%EC%83%81-cf8ae5176042) · 9,001자
- 07-08　[Decentralized Storage (하)](https://medium.com/decipher-media/decentralized-storage-%ED%95%98-16c64c8544a9) · 16,092자
- 07-23　[BitVM: Smarter Bitcoin Smarter (하)](https://medium.com/decipher-media/bitvm-smarter-bitcoin-smarter-%ED%95%98-55b2b20cd1cf) · 15,574자
- 08-31　[\[print(’Hello Builder!’) Series\] 5. print(’Hello Builder!’) Series 활용 방안](https://medium.com/decipher-media/print-hello-builder-series-5-print-hello-builder-series-%ED%99%9C%EC%9A%A9-%EB%B0%A9%EC%95%88-f4b4696fe179) · 10,961자
- 08-31　[이더리움 트랜잭션의 의미를 실시간으로 추출해보자!](https://medium.com/decipher-media/%EC%9D%B4%EB%8D%94%EB%A6%AC%EC%9B%80-%ED%8A%B8%EB%9E%9C%EC%9E%AD%EC%85%98%EC%9D%98-%EC%9D%98%EB%AF%B8%EB%A5%BC-%EC%8B%A4%EC%8B%9C%EA%B0%84%EC%9C%BC%EB%A1%9C-%EC%B6%94%EC%B6%9C%ED%95%B4%EB%B3%B4%EC%9E%90-188830b6eb1c) · 9,069자
- 08-31　[\[print(’Hello Builder!’) Series\] 2. 개발환경, 블록체인 인프라](https://medium.com/decipher-media/2%ED%8E%B8-%EA%B0%9C%EB%B0%9C%ED%99%98%EA%B2%BD-%EB%B8%94%EB%A1%9D%EC%B2%B4%EC%9D%B8-%EC%9D%B8%ED%94%84%EB%9D%BC-a96d7394740a) · 13,836자
- 09-01　[탈중앙화 AI 톺아보기 (상)](https://medium.com/decipher-media/%ED%83%88%EC%A4%91%EC%95%99%ED%99%94-ai-%ED%86%BA%EC%95%84%EB%B3%B4%EA%B8%B0-%EC%83%81-8384ac489589) · 21,583자
- 10-16　[Deep dive into SVM](https://medium.com/decipher-media/deep-dive-into-svm-0e67657df956) · 19,821자
- 10-26　[이더리움 Pectra & Fusaka Upgrade 톺아보기](https://medium.com/decipher-media/%EC%9D%B4%EB%8D%94%EB%A6%AC%EC%9B%80%EC%9D%98-pectra-fusaka-upgrade-%ED%86%BA%EC%95%84%EB%B3%B4%EA%B8%B0-0962ea257b1b) · 27,678자
- 11-30　[스테이블코인의 가치는 어디에서 오는가 (하)](https://medium.com/decipher-media/%EC%8A%A4%ED%85%8C%EC%9D%B4%EB%B8%94%EC%BD%94%EC%9D%B8%EC%9D%98-%EA%B0%80%EC%B9%98%EB%8A%94-%EC%96%B4%EB%94%94%EC%97%90%EC%84%9C-%EC%98%A4%EB%8A%94%EA%B0%80-%ED%95%98-a8f6e8a1000b) · 5,579자

### 2025년

- 02-28　[Substrate와 Polkadot 2.0](https://medium.com/decipher-media/substrate%EC%99%80-polkadot-2-0-bb2f02270166) · 7,518자
- 03-21　[Based Rollup 시리즈 — 2. Based Rollup의 구현 방법과 구조 개선](https://medium.com/decipher-media/based-rollup-%EC%8B%9C%EB%A6%AC%EC%A6%88-2-based-rollup%EC%9D%98-%EA%B5%AC%ED%98%84-%EB%B0%A9%EB%B2%95%EA%B3%BC-%EA%B5%AC%EC%A1%B0-%EA%B0%9C%EC%84%A0-2bfa22392827) · 27,551자
- 03-21　[Based Rollup 시리즈 — 1. Based Rollup 이란?](https://medium.com/decipher-media/based-rollup-%EC%8B%9C%EB%A6%AC%EC%A6%88-1-based-rollup-%EC%9D%B4%EB%9E%80-ae71a69f2b59) · 13,275자
- 03-31　[가상자산 현물 ETF 도입을 위한 법적 쟁점과 과제 — 비트코인 현물 ETF 중심으로](https://medium.com/decipher-media/%EA%B0%80%EC%83%81%EC%9E%90%EC%82%B0-%ED%98%84%EB%AC%BC-etf-%EB%8F%84%EC%9E%85%EC%9D%84-%EC%9C%84%ED%95%9C-%EB%B2%95%EC%A0%81-%EC%9F%81%EC%A0%90%EA%B3%BC-%EA%B3%BC%EC%A0%9C-%EB%B9%84%ED%8A%B8%EC%BD%94%EC%9D%B8-%ED%98%84%EB%AC%BC-etf-%EC%A4%91%EC%8B%AC%EC%9C%BC%EB%A1%9C-94928c5451d4) · 15,944자
- 04-05　[\[KOR\] Deep dive into Sui](https://medium.com/decipher-media/kor-deep-dive-into-sui-332bf19eee92) · 34,054자
- 04-27　[Exploring the Landscape of zkVMs](https://medium.com/decipher-media/exploring-the-landscape-of-zkvms-436813427a90) · 20,490자
- 05-31　[MegaETH & Ethereum: Competition or Symbiosis?](https://medium.com/decipher-media/megaeth-ethereum-competition-or-symbiosis-091f78fbfe13) · 21,149자
- 06-14　[Post-Quantum Blockchain](https://medium.com/decipher-media/post-quantum-blockchain-e66c79f40073) · 21,258자
- 06-27　[비트코인과 전통자산의 만남](https://medium.com/decipher-media/%EB%B9%84%ED%8A%B8%EC%BD%94%EC%9D%B8%EA%B3%BC-%EC%A0%84%ED%86%B5%EC%9E%90%EC%82%B0%EC%9D%98-%EB%A7%8C%EB%82%A8-ac0e2a988235) · 28,966자
- 11-30　[No. 1 DeFi - Aave](https://medium.com/decipher-media/no-1-defi-aave-c4a9f0e763da) · 24,465자
