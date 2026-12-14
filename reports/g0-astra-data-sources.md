# G0 데이터 소스 확인과 사건 선정 준비

**판정은 실측 보류다.** 공개 문서에서 형식과 공개 범위를 확인했다. 이 작업 환경에서 데이터 서버의 DNS 조회가 실패해 원자료 행 수, ZIP 용량, 일별 파일 유무와 Blockscout 실효 한도는 측정하지 못했다. 실데이터 사건 선정, 후보 평가, 입찰·릴레이 행 조회는 하지 않았다. [계약](../contracts/02-astra-pipeline.md)과 [게이트](../docs/orchestration.md)에 따라 실제 선정은 G1 동결과 Muse 지시 뒤에 진행한다.

## 확인 기록

- **직접 요청** · 2026-12-14 14:43:07~08 UTC에 `make probe` 실행. [검사 코드](../src/probe_sources.py)가 보낸 요청은 아래와 같다. 각 검사의 첫 요청에서 `URLError [Errno 8] nodename nor servname provided, or not known` 발생. 출력은 `Planned checks 7 failures {'URLError': 7}`였다. HTTP 응답 전 실패했으므로 제공자 차단, 파일 부재, 호출 한도 초과 여부는 알 수 없다. 네트워크 권한 요청은 승인 시스템에서 `approval request failed`로 거절됐다.
- **웹 문헌 확인** · 같은 날 Xatu 공식 스키마는 14:41:23 UTC, Binance와 Blockscout 공식 문서는 14:43:17~18 UTC에 재확인했다. 아래 시각은 열람 시각이다. 웹 도구에서 [Binance 디렉터리](https://data.binance.vision/?prefix=data/spot/daily/klines/ETHUSDT/1s/)는 목록 헤더만 보였다. 개별 ZIP·체크섬, 정규 블록 Parquet, Blockscout 내부 호출 응답도 해당 도구로 읽을 수 없었다.
- **보관** · 데이터 응답 본문을 받지 못해 [다운로드 원장](../data/provenance.md)에 추가할 파일이 없다. 재실행 시 GET·POST 응답 본문별로 원본 해시와 행 수를 남긴다. HEAD는 크기와 상태만 표준 출력에 기록한다.

| 검사 | 첫 요청 | 미확인 사항 |
|---|---|---|
| Binance | `GET` [체크섬](https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-15.zip.CHECKSUM), `HEAD` [일별 ZIP](https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-15.zip) | 체크섬 검증 전 ZIP 본문 수집 중단. 실제 CSV 열·행 수 및 압축 용량 미확인 |
| Xatu | 아래 각 테이블의 `2026/9/15.parquet`에 HEAD만 요청 | 이후 날짜 순회 중단. 파티션 누락과 실제 슬롯 충족률 미확인 |
| Blockscout | `POST /api/eth-rpc`, `GET /api/v2/transactions/{hash}/internal-transactions` | 상태 코드, 응답 필드, 페이지 수와 제한 헤더 미확인 |

## Binance 현물 ETHUSDT

[공식 배포 안내](https://github.com/binance/binance-public-data#spot)에 따르면 일별 파일은 다음 날 공개되며 현물은 2025-01-01부터 마이크로초를 사용한다. 일별 경로는 `https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-YYYY-MM-DD.zip`이다. 파일별 `.CHECKSUM`과 SHA-256을 대조한다. 12월 14일 전체를 포함한다면 해당 일자의 게시를 기다려야 한다.

[공식 Klines 스키마](https://github.com/binance/binance-public-data#klines)의 12개 열 중 시가 시각, 종가, 종가 시각은 각각 1·5·7번째다. 검사는 첫날 ZIP의 행 수, 열 수, UTC 자정부터의 초 단위 연속성과 종가 시각만 확인한다. 가격을 출력하거나 수익률을 계산하지 않는다. 일별 HEAD는 게시된 ZIP의 Content-Length 합계와 누락 날짜를 출력한다.

[brief](../docs/brief.md)와 [D1](../docs/decisions.md)의 양 끝 날짜 및 ‘최근 90일’ 표현은 포함 규칙에 따라 달라진다. 아래 값은 `make plan`이 계산한 **계획치**다. 합성 CSV는 [고정 예시](../src/pipeline.py)의 행당 144바이트를 가정했다. 실제 행 길이는 가격·수량·거래 수 등에 따라 달라진다. 압축률과 전송량은 미확인이다.

| UTC 시가 범위, 시작 포함·종료 제외 | 일수 | 예상 초봉 수 | 비교 가능한 창 | 합성 CSV 바이트 |
|---|---:|---:|---:|---:|
| 2026-09-15 ~ 2026-12-14 | 90 | 7,776,000 | 7,775,400 | 1,119,744,000 |
| 2026-09-15 ~ 2026-12-15 | 91 | 7,862,400 | 7,861,800 | 1,132,185,600 |

**G1 결정 필요.** 날짜 경계와 시간대, 시작 전 종가 사용 여부, 동률 처리, 종가 시각과 다음 초 경계 중 어느 시각을 기준으로 삼을지 동결한다. 미게시 일자를 임의로 빼거나 릴레이 자료 유무로 선정 구간을 바꾸지 않는다.

[선정기](../src/select_event.py)는 검토용 규칙으로 구간 안 종가끼리 매초 `close(t) / close(t−600초) − 1`을 비교한다. 종료 시각은 Binance 종가 타임스탬프(시가 시각 + 999,999µs)를 그대로 쓴다. 과거 종가 600개를 유지하며 십진 문자열을 유리수로 비교한다. UTC `--start`, `--stop`과 `--ties earliest|latest|error`를 모두 명시해야 한다. 시간순 일별 CSV 또는 ZIP을 받으며 누락, 중복, 역순, 밀리초 입력, 불완전한 끝 구간, 비정상 종가는 오류로 처리한다. 입력 파일의 상품과 현물 출처는 G1에서 원장 및 체크섬과 대조해야 한다. 파일명만으로는 검증할 수 없다.

## Xatu mainnet

[공개 Parquet 경로](https://github.com/ethpandaops/xatu-data#querying-public-parquet-files)는 `https://data.ethpandaops.io/xatu/mainnet/databases/default/{table}/{YYYY}/{M}/{D}.parquet`이다. 월·일은 앞에 0을 채우지 않는다. 공개 스키마의 일별 파티션 기준은 `slot_start_date_time`이다. 관리형 ClickHouse에는 별도 접근 권한이 필요하다.

아래 열 수는 공개 스키마의 Columns 표에서 필드 행을 센 결과다. 날짜 교집합은 `make plan`의 계산치다. 카탈로그의 시작·종료 범위 안에도 결측 파일이나 관측 공백이 있을 수 있다.

| 공식 스키마 | 열 수 | mainnet 표기 범위 | 위 두 구간과 겹치는 일수 |
|---|---:|---|---|
| [canonical_beacon_block](https://github.com/ethpandaops/xatu-data/blob/master/schema/canonical_beacon_.md#canonical_beacon_block) | 34 | 2020-12-01 ~ 2026-12-12 | 89/90, 89/91 |
| [mev_relay_proposer_payload_delivered](https://github.com/ethpandaops/xatu-data/blob/master/schema/mev_relay_.md#mev_relay_proposer_payload_delivered) | 35 | 2020-12-01 ~ 2026-12-11 | 88/90, 88/91 |
| [mev_relay_bid_trace](https://github.com/ethpandaops/xatu-data/blob/master/schema/mev_relay_.md#mev_relay_bid_trace) | 41 | 2024-09-13 ~ 2026-12-11 | 88/90, 88/91 |

**Q4 조인 제안.** 동결 후 정규 체인 중심으로 다음 순서로 검증한다.

- 예상 슬롯에 finalized `canonical_beacon_block`을 왼쪽 조인한다. `meta_network_name, slot`별 `block_root` 충돌, `execution_payload_block_hash` 결측, `payload_present`의 포크별 의미를 확인한다. 누락 슬롯은 파일 결측·수집 공백·실제 미제안으로 구분할 근거가 생길 때까지 미상으로 둔다.
- 전달 기록을 `meta_network_name, slot, execution_payload_block_hash = block_hash`로 연결하고 실행 블록 번호도 대조한다. 비콘 루트와 실행 해시를 구분한다. 여러 릴레이에서 같은 해시를 관측하면 릴레이별로 보존하고 정규 블록 집계 시 중복을 제거한다. 미관측을 로컬 빌드로 판정하지 않는다.
- 경쟁 후보는 네트워크·슬롯·`relay_name`별로 남기고 부모 해시 정합성을 검사한다. 채택 해시는 일치 표시용이다. 이에 해당하는 행만 남기면 다른 후보가 사라진다. `timestamp_ms`와 수집 시각을 구분한다. `value`는 전달 스키마에 wei로 기재됐으나 trace의 UInt256 타입과 설명이 일관되지 않아 단위 검산 전 계산을 보류한다.
- G2에서는 정규 블록 수를 분모로 전달·입찰 기록이 연결된 블록 수와 비율을 릴레이·구간별로 따로 보고한다. 릴레이에서 관측한 범위 밖의 경쟁과 반사실 수익은 추론하지 않는다.

## Blockscout 영수증과 내부 호출

[분석 기간 밖의 공개 거래](https://etherscan.io/tx/0x3fb79e94694348e8c08bea037fe507ee267b704fc0a8dd6c54cc1d57a2320d89)를 고정했다. [검사 코드](../src/probe_sources.py)의 `TX`가 요청에 사용한 해시다.

- [ETH RPC](https://docs.blockscout.com/devs/apis/rpc/eth-rpc)의 `https://eth.blockscout.com/api/eth-rpc`에 `eth_getTransactionReceipt`를 요청한다. 문서 예시의 `transactionHash, blockHash, status, gasUsed, effectiveGasPrice, logs`를 G2에서 검산한다. [gettxreceiptstatus](https://docs.blockscout.com/devs/apis/rpc/transaction)는 상태만 제공하므로 영수증 대체물로 쓰지 않는다.
- 내부 호출 검사는 [거래별 API](https://eth.blockscout.com/api/v2/transactions/0x3fb79e94694348e8c08bea037fe507ee267b704fc0a8dd6c54cc1d57a2320d89/internal-transactions)의 첫 페이지에서 `items` 수와 `next_page_params` 유무를 확인하도록 작성했다. G2 수집 시 커서가 끝날 때까지 검증하고 잘린 결과는 미완료로 남긴다.
- [공식 한도](https://docs.blockscout.com/devs/apis/requests-and-limits)에 공개된 인스턴스 기본값은 무키 IP당 분당 300회다. 인스턴스별 설정이 가능하고 기존 방식의 폐지 공지가 있다. 문서의 무료 플랜 초당 5회와 별도다. [기본 설정](https://github.com/blockscout/blockscout/blob/master/apps/block_scout_web/priv/rate_limit_config.json)의 주소별 CSV 제한이나 [구형 txlistinternal](https://docs.blockscout.com/devs/apis/rpc/account)의 최대 10,000건을 거래별 REST에 적용하지 않는다.
- [연구계획 §4](../docs/시장급락과-이더리움-블록경매-연구계획.md)의 제한 이력을 고려해 부하 시험 없이 순차 호출한다. 한도·잔여량·Retry-After 헤더를 확인하고 HTTP 429나 인증 차단 시 해당 호스트 검사를 중단한다. 실제 한도는 응답 헤더만으로도 확정할 수 없을 수 있다. 캐시와 누락 목록을 남기고 공개 접근이 불가능하면 Muse에 보고한다. 대안은 승인된 공개 실행 노드의 영수증과 추적 자료를 별도 검증하거나 내부 호출 분석을 보류하는 것이다. 결측을 지급액 0으로 채우지 않는다.

## 재현과 인계

- `make check plan`으로 네트워크 없이 합성 테스트와 계획치를 재현한다. Python 3.9.6에서 11개 테스트가 통과했다. 합성 CLI 검증은 601개 봉과 비교 창 1개에서 100 → 75의 단순수익률 `-1/4`을 반환했다. 실제 사건 기준점은 없다.
- 네트워크 허용 후 `make probe`로 위 검사를 재실행한다. 검사는 양 끝 날짜를 포함하는 파일 목록을 대상으로 한다. 이 범위는 가용성 조사용이다. Xatu는 리다이렉트와 응답 본문 읽기를 막고 HEAD만 허용한다. 실측 증빙에는 일별 상태·바이트 합계, 표본 체크섬 및 행 수, 실제 응답 필드와 제한 헤더를 추가해야 한다.
- G0는 Python 표준 라이브러리만 사용한다. Q6은 같은 인터프리터로 저장소 안에 `python3 -m venv .venv`를 만들고 `make PYTHON=.venv/bin/python check plan`으로 확인하는 방안을 제안한다. 설치는 하지 않았다. G2에서 Parquet 의존성이 필요해지면 해당 Python과 macOS 아키텍처용 wheel을 확인하고 직접·전이 의존성 버전과 해시를 고정한 뒤 `pip --require-hashes`로 재현한다.
- [파이프라인 인터페이스](../src/pipeline.py)는 동결 구간 → 정규 블록 → 거래·영수증·내부 호출 및 릴레이별 기록 → 지표·매칭으로 분리했다. [미결 사항](../docs/decisions.md)의 Q1 청산·혼합 스왑·토큰 귀속, Q2 제안자 지급·수수료·로컬 빌드, Q3 중복·동시 입찰과 경쟁 정의, Q5 매칭 기준 및 최소 표본은 G0 통합 전 계산하지 않는다.
