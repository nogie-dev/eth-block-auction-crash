# G2 구간별 정규 블록과 릴레이 전달 기록

**G2 전달 기준 주 릴레이는 Ultra Sound다.** 비교군 정규 블록 2,393개 중 2,017개에서 같은 슬롯·실행 해시의 전달 기록을 확인했다(84.29%). 비교군만 읽은 [선정 코드](../src/g2_coverage.py)는 사건일을 넣거나 단독 1위가 없으면 선정을 중단한다.

## 수집 전 정한 범위와 선정 기준

[확정 기준점](g1-event-selection.md)은 `2026-12-04T22:48:49Z`다. [동결 규칙](../docs/g1-event-freeze.md)에 따라 각 UTC 날짜의 `[21:48:49, 23:48:49)`에 시작하는 슬롯을 쓴다. [메인넷 genesis_time](https://github.com/eth-clients/mainnet/blob/main/README.md)과 [슬롯 길이](https://github.com/ethereum/consensus-specs/blob/master/configs/mainnet.yaml)에서 슬롯 시작 Unix 초를 `1606824023 + 12 × slot`으로 계산한다. 정규 블록 행이 없는 슬롯은 남기고 블록 통계에서 뺀다.

**주 릴레이의 두 관측 기준** · 이번 G2 지시의 선정 자료는 `delivered`다. 비교군 4개 구간의 정규 블록 수를 합쳐 분모로 삼고, 각 릴레이의 전달 기록에서 같은 슬롯과 정규 실행 블록 해시가 확인된 슬롯 수를 분자로 삼는다. [Q4 중복 제거 규칙](g0-fable-methodology.md#q4-xatu-테이블-조인-키-정규-블록-결측-슬롯)을 적용한 뒤 릴레이마다 슬롯당 한 번만 센다. 이 관측률이 가장 높은 릴레이를 G2 전달 기준 주 릴레이로 선정한다. 동률이면 임의로 고르지 않는다. 비교일 자료만으로 먼저 선정하고 사건일 파일을 받는다.

[결정 Q3](../docs/decisions.md)의 경쟁 분석용 관측률은 정규 해시가 **입찰 기록**에 나타난 비율이다. 전달 기록만으로 이를 계산할 수 없다. 이번 단계에서는 입찰 파일을 받지 않으므로 Q3 기준 확정은 보류한다. 두 기준의 차이는 사건일 입찰을 열기 전에 해소해야 한다. 관측률은 Xatu가 수집한 범위에 한정한다.

## 비교군별 전달 관측률

각 칸은 전달이 확인된 슬롯 수 / 정규 블록 수와 그 비율이다. 같은 슬롯을 여러 릴레이에서 관측할 수 있다. 비교군에서 적어도 한 곳의 전달이 확인된 정규 블록은 2,197개다.

| 릴레이 | 11월 6일 | 11월 13일 | 11월 20일 | 11월 27일 | 4주 합산 |
|---|---:|---:|---:|---:|---:|
| Ultra Sound | 512/596 (85.91%) | 524/600 (87.33%) | 474/600 (79.00%) | 507/597 (84.92%) | 2017/2393 (84.29%) |
| Aestus | 294/596 (49.33%) | 297/600 (49.50%) | 323/600 (53.83%) | 327/597 (54.77%) | 1241/2393 (51.86%) |
| Titan Relay | 296/596 (49.66%) | 294/600 (49.00%) | 287/600 (47.83%) | 308/597 (51.59%) | 1185/2393 (49.52%) |
| BloXroute Regulated | 237/596 (39.77%) | 170/600 (28.33%) | 159/600 (26.50%) | 192/597 (32.16%) | 758/2393 (31.68%) |
| Flashbots | 24/596 (4.03%) | 36/600 (6.00%) | 29/600 (4.83%) | 17/597 (2.85%) | 106/2393 (4.43%) |
| Agnostic Gnosis | 8/596 (1.34%) | 14/600 (2.33%) | 9/600 (1.50%) | 1/597 (0.17%) | 32/2393 (1.34%) |
| EthGas | 5/596 (0.84%) | 0/600 (0.00%) | 4/600 (0.67%) | 4/597 (0.67%) | 13/2393 (0.54%) |

선정 전 `.venv/bin/python -m src.g2_xatu controls`, `.venv/bin/python -m src.g2_coverage --controls-only --fetch-headers` 순으로 수집·검증했다. `.venv/bin/python -m src.g2_coverage --controls-only`로 재확인했다. 비교군의 슬롯 2,400개를 담은 `data/raw/xatu/slots-controls.csv`를 원본과 대조했다. 빈 슬롯 7개 중 11월 27일 슬롯 `15749909`의 Ultra Sound 전달 기록은 정규 블록과 연결할 수 없어 제외했다. 선정 커밋 `02ffe04`는 UTC 2026-12-14 16:38:04에 완료했고 사건일 파일 수집 완료 시각은 각각 16:38:05, 16:38:07이었다.

## 사건일과 비교일 슬롯 QA

**관측 결과** · 슬롯 3,000개 중 정규 블록은 2,992개, 빈 슬롯은 8개다. 같은 슬롯의 정규 행 중복, `block_root` 충돌, 비콘·실행 부모 연결 단절, 필수 실행 페이로드 결측은 모두 0건이다. 첫 슬롯은 매일 UTC 21:48:59, 마지막 슬롯은 23:48:47에 시작했다. 아래 슬롯·실행 블록 번호 범위는 양 끝을 포함한다.

| 날짜 (UTC) | 슬롯 번호 | 정규 블록 / 슬롯 | 빈 슬롯 번호 | 실행 블록 번호 | 전달 확인 블록 |
|---|---|---:|---|---|---:|
| 2026-11-06 | 15598143–15598742 | 596/600 | 15598154, 15598304, 15598497, 15598577 | 26358602–26359197 | 553 |
| 2026-11-13 | 15648543–15649142 | 600/600 | 없음 | 26408837–26409436 | 563 |
| 2026-11-20 | 15698943–15699542 | 600/600 | 없음 | 26459095–26459694 | 533 |
| 2026-11-27 | 15749343–15749942 | 597/600 | 15749748, 15749833, 15749909 | 26509341–26509937 | 548 |
| **2026-12-04 사건** | **15799743–15800342** | **599/600** | **15799890** | **26559586–26560184** | **576** |

**확정 여부** · [Xatu 정규 테이블](https://github.com/ethpandaops/xatu-data/blob/master/schema/canonical_beacon_.md#canonical_beacon_block)은 확정 체인에서 유도되며 실측 파일에는 `finalized` 열이 없다. 각 구간의 마지막 정규 슬롯을 [Beacon 헤더 API](https://github.com/ethereum/beacon-APIs/blob/master/apis/beacon/blocks/header.yaml)로 직접 확인했다. [PublicNode 응답 5개](../data/provenance.md#g2-xatu) 모두 `finalized=true`, `canonical=true`, `execution_optimistic=false`였고 슬롯·루트·부모 루트가 Xatu와 일치했다. 나머지 구간 내 블록의 확정 여부는 이 헤더까지의 부모 루트 연결로 검증했다. 구간 경계 밖의 직전·직후 정규 블록까지 비콘 부모 루트, 실행 부모 해시와 연속 블록 번호를 검사했다. 빈 슬롯 양쪽도 연결됐다.

**실행 페이로드** · 모든 구간의 `block_version`은 `fulu`이고 `payload_present` 값은 전부 null이었다. 이 플래그만으로 결측을 판정하지 않았다. `execution_payload_` 접두사의 `block_hash`, `block_number`, `parent_hash`, `fee_recipient`, `base_fee_per_gas`, `gas_limit`, `gas_used`, `transactions_count`를 검사했다. 날짜별 필수 열은 동일했고 사건일 전달 파일에는 `meta_client_clock_drift`가 추가됐다. 원장의 Parquet 열 수는 중첩 필드를 펼친 말단 열 수다.

**전달 기록** · 두 테이블에서 메인넷과 슬롯 시작 시각을 확인했다. 구간 내 전달 25,579행 중 `(relay_name, slot, block_hash, value)` 중복 18,838행을 빼고 6,741행을 남겼다. 슬롯과 해시가 맞으면 실행 블록 번호도 대조했다. 연결되지 않은 1행은 위 비교군의 빈 슬롯에 해당한다. 한 곳 이상에서 전달이 확인된 정규 블록은 2,773개이고, 나머지 219개는 전달 미관측으로 남겼다. 자체 빌드나 실제 지급 여부를 추론하지 않았다. `value`는 원본 바이트로 중복 제거에만 썼다.

| 날짜 (UTC) | 전달 원본 행 | 중복 제거 행 수 | 남은 행 | 미연결 행 |
|---|---:|---:|---:|---:|
| 2026-11-06 | 5,409 | 4,033 | 1,376 | 0 |
| 2026-11-13 | 5,251 | 3,916 | 1,335 | 0 |
| 2026-11-20 | 5,020 | 3,735 | 1,285 | 0 |
| 2026-11-27 | 5,325 | 3,968 | 1,357 | 1 |
| 2026-12-04 | 4,574 | 3,186 | 1,388 | 0 |

[수집기](../src/g2_xatu.py)로 받은 일별 파일은 `canonical_beacon_block` 5개(35,881행, 9,625,722 B)와 `mev_relay_proposer_payload_delivered` 5개(285,818행, 7,972,496 B)다. [응답별 원장](../data/provenance.md#g2-xatu)에 URL, 시각, 크기, 행 수와 SHA-256을 기록했다. 슬롯별 결과는 `data/raw/xatu/slots-all.csv`로 재생성된다. 빈 슬롯도 행으로 남는다.

## 실행 계층 파일과 표본

[실행 계층 검사기](../src/g2_execution.py)는 정규 실행 블록 번호를 [Xatu의 1,000블록 단위](https://github.com/ethpandaops/xatu-data#querying-public-parquet-files)로 묶었다. 필요한 묶음 8개에 대해 거래·트레이스·로그 파일 24개가 모두 HEAD에 HTTP 200과 양의 길이를 반환했다. **전체 파일을 받을 경우 예상 전송량은 1,837,329,203 B**다. 아래 셀은 2026-12-14 UTC에 확인한 시각과 Content-Length(B)다.

`HEAD https://data.ethpandaops.io/xatu/mainnet/databases/default/{table}/1000/{시작 블록}.parquet`

| 대상일 | 시작 블록 | 거래 | 트레이스 | 로그 |
|---|---:|---:|---:|---:|
| 2026-11-06 | 26358000 | 16:39:14 / 65,381,215 | 16:39:15 / 155,843,564 | 16:39:15 / 37,584,618 |
| 2026-11-06 | 26359000 | 16:39:16 / 54,300,868 | 16:39:16 / 115,880,627 | 16:39:17 / 45,370,901 |
| 2026-11-13 | 26408000 | 16:39:17 / 65,395,680 | 16:39:17 / 126,109,046 | 16:39:18 / 43,049,029 |
| 2026-11-13 | 26409000 | 16:39:19 / 75,182,726 | 16:39:19 / 133,390,115 | 16:39:20 / 57,476,220 |
| 2026-11-20 | 26459000 | 16:39:20 / 65,726,590 | 16:39:21 / 132,295,867 | 16:39:21 / 45,178,089 |
| 2026-11-27 | 26509000 | 16:39:22 / 57,974,230 | 16:39:22 / 121,843,951 | 16:39:23 / 40,616,892 |
| 2026-12-04 | 26559000 | 16:39:23 / 51,456,129 | 16:39:24 / 123,239,622 | 16:39:24 / 33,676,739 |
| 2026-12-04 | 26560000 | 16:39:25 / 44,436,490 | 16:39:25 / 115,213,176 | 16:39:26 / 30,706,819 |
| 합계 (B) | | 479,853,928 | 1,023,815,968 | 333,659,307 |

**표본 실측** · 첫 비교일의 `26358000.parquet`에서 각 테이블의 끝 65,536 B와 첫 행 그룹의 `block_number` 열만 Range GET으로 읽었다. 부분 응답 6건은 모두 HTTP 206이고 본문 합계는 206,967 B다. [원장](../data/provenance.md#g2-xatu)의 해시는 해당 바이트 범위에만 적용된다. 표본의 행 수는 디코딩한 블록 번호 개수다. 전체 행 수와 열 형식은 해당 파일의 Parquet 메타데이터에서 읽었다.

| 테이블 | 전체 행 수 | 표본 행 수 | 표본 블록 번호 범위 | 확인한 주요 열과 형식 |
|---|---:|---:|---|---|
| `canonical_execution_transaction` | 287,457 | 287,457 | 26358000–26358999 | `gas_used` uint64, `gas_price` 고정 16 B, `value` 고정 32 B, `success` bool |
| `canonical_execution_traces` | 2,191,597 | 628,656 | 26358000–26358276 | `action_from`, `action_to`, `trace_address`, `error` binary, `action_value` 고정 32 B |
| `canonical_execution_logs` | 835,737 | 835,737 | 26358000–26358999 | `log_index` uint32, `address`, `topic0`–`topic3`, `data` binary |

세 표본의 공통 열은 `block_number` uint64, `transaction_index` uint64, `transaction_hash` 고정 66 B 등을 포함한다. 전체 스키마는 `.venv/bin/python -m src.g2_execution`으로 확인한다. 다른 묶음의 스키마와 행 완전성은 HEAD로 확인할 수 없다.

**후속 검증** · 표본 셋에 `block_hash` 열이 없다. [Xatu 실행 블록 스키마](https://github.com/ethpandaops/xatu-data/blob/master/schema/canonical_execution_.md#canonical_execution_block)의 `canonical_execution_block`에서 번호와 해시를 함께 대조할 수 있다. 이 테이블의 본문은 이번에 받지 않았다. [결정 Q1·Q4](../docs/decisions.md)에 따른 주소 목록 동결 전이라 사건일 로그도 HEAD로만 확인했다. [회귀 시험](g0-fable-methodology.md)의 `value` 바이트 순서, `gas_price` 실효 가격 여부와 실제 지급 검증은 남아 있다.

## 입찰 파일 용량 계획

`mev_relay_bid_trace` 본문은 받지 않았다. 아래 예상량의 근거는 [G0 일별 HEAD의 Content-Length](../data/provenance.md#g0-일별-head-실측)다. 후속 단계에서 Q3를 적용하려면 사건 입찰을 열기 전에 비교군 파일로 먼저 관측률을 계산해야 한다.

| 날짜 (UTC) | 용도 | 예상 바이트 |
|---|---|---:|
| 2026-11-06 | 비교 | 1,738,854,454 |
| 2026-11-13 | 비교 | 1,651,209,457 |
| 2026-11-20 | 비교 | 1,788,640,509 |
| 2026-11-27 | 비교 | 1,822,990,886 |
| 2026-12-04 | 사건 | 2,010,497,739 |

비교군 합계 7,001,695,306 B, 사건일 포함 9,012,193,045 B(약 9.012 GB)다. [로컬 검산](../src/g2_audit.py) 시각 `2026-12-14T16:41:07Z`의 디스크 여유는 194,020,384,768 B(약 180.7 GiB)였다. 예상량은 압축 원본 기준이며 중간 산출물 공간은 포함하지 않는다.

## 재현 환경

홈서버 CPython 3.9.6, macOS x86_64에서 저장소 안에 가상환경을 만들었다. [PyPI 배포 파일](https://pypi.org/project/pyarrow/21.0.0/#files)과 [잠금 파일](../src/requirements-g2.txt)의 SHA-256을 대조하고 [원장](../data/provenance.md#g2-분석-환경)의 wheel을 로컬에서 설치했다.

```sh
python3 -m venv .venv
.venv/bin/python -m pip --isolated --disable-pip-version-check install --no-index --no-cache-dir --only-binary=:all: --require-hashes --find-links=.venv/wheels -r src/requirements-g2.txt
.venv/bin/python -m pip --isolated --disable-pip-version-check check
```

`pip check`는 의존성 오류가 없었고 `pip freeze` 결과는 `pyarrow==21.0.0`이었다. 새 환경에서 PyPI로 직접 설치할 때는 `--no-index`와 `--find-links=.venv/wheels`를 빼고 실행한다.

## 수집과 오프라인 재검사

실행 순서는 아래와 같다. 처음 두 명령 후 비교군 결과를 커밋했다. 이미 보관된 일별 파일·헤더·표본은 다시 받지 않는다. `--head`는 네트워크를 다시 조회한다.

```sh
.venv/bin/python -m src.g2_xatu controls
.venv/bin/python -m src.g2_coverage --controls-only --fetch-headers
# 비교군 선정 커밋 02ffe04
.venv/bin/python -m src.g2_xatu event
.venv/bin/python -m src.g2_coverage --fetch-headers
.venv/bin/python -m src.g2_execution --head
.venv/bin/python -m src.g2_execution --sample
```

- `make check`는 합성 테스트 25개를 통과했다. 구간 경계, 빈 슬롯과 체인 단절, 확정 헤더, 전달 중복, 사건일 선정 입력 차단과 입찰 다운로드 차단을 포함한다.
- `make g2-verify`는 로컬 입력으로 비교군과 전체 슬롯을 재생성했다. 비교군 행이 동일했고, 실행 계층 표본을 다시 디코딩했다. 일별 원본 10개, 확정 헤더 5개, 부분 응답 6개를 [원장](../data/provenance.md#g2-xatu)의 요청·크기·행 수·해시와 대조했다.
