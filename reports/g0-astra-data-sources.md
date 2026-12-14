# G0 데이터 소스 확인과 사건 선정 준비

**요청한 표본과 일별 파일 검사를 마쳤다.** 2026-12-14 UTC에 Binance 일별 ZIP의 체크섬과 CSV 구조를 검증했고, Xatu 세 테이블의 일별 객체와 Blockscout 영수증·내부 호출 응답을 확인했다. [G1 초안](../docs/g1-event-freeze.md)에 따라 파일 날짜는 UTC `[2026-09-15, 2026-12-14)`의 90일이다. 마지막 파일 날짜는 12월 13일이다.

[검사 코드](../src/probe_sources.py)는 Xatu에 HEAD만 보냈다. 리다이렉트를 따르지 않았고 Parquet 본문과 입찰 행을 읽지 않았다. 가격 수익률 계산, 후보 평가, 사건 선정도 하지 않았다. [원장](../data/provenance.md)에 일별 응답 시각과 크기, GET·POST의 요청 내용과 응답별 SHA-256을 기록했다. 원본은 메모리에서만 검사했다.

## Binance 현물 ETHUSDT 1초봉

**실측** · 15:17:45 UTC에 [체크섬](https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-15.zip.CHECKSUM)과 [첫날 ZIP](https://data.binance.vision/data/spot/daily/klines/ETHUSDT/1s/ETHUSDT-1s-2026-09-15.zip)을 GET으로 받았다. 모두 HTTP 200이었다.

| 검사 | 관측 결과 |
|---|---|
| [공식 체크섬](https://github.com/binance/binance-public-data#checksum)과 대조 | 91 B의 체크섬 파일에 적힌 파일명과 ZIP 이름이 일치했다. ZIP의 SHA-256도 `589a066a08f0048f00a5a7ec4c6ea5d5f193e79d8a5002b844e00e2882ad538f`로 일치했다. |
| 압축 파일과 CSV | ZIP 2,206,944 B 안에 `ETHUSDT-1s-2026-09-15.csv` 한 개, 압축 해제 후 12,277,555 B |
| 행·열 | 헤더 없이 86,400행, 모든 행 12열 |
| 시각 | 첫 시가 시각은 00:00:00.000000 UTC, 마지막 종가 시각은 23:59:59.999999 UTC다. 시가 시각은 1초 간격으로 이어졌고 각 종가 시각은 해당 시가 시각보다 999,999 µs 뒤다. |
| 일별 ZIP HEAD | 15:17:46~15:18:34 UTC에 90/90개 HTTP 200, Content-Length 합계 180,910,764 B. 첫날 크기는 GET 결과와 일치했다. |

열의 **의미**는 [공식 Klines 스키마](https://github.com/binance/binance-public-data#klines)를 따랐다. 순서대로 시가 시각, 시가, 고가, 저가, 종가, 거래량, 종가 시각, 호가 통화 거래량, 거래 수, 매수자 주도 거래의 기준 통화 거래량과 호가 통화 거래량, 미사용 열이다. 표본에서는 열 수와 시각을 검증했다. 다른 날짜의 본문·체크섬과 가격 값의 정확성은 검증 범위 밖이다.

**계획치** · `make plan`에서 결측이 없다고 가정한 90일 분량은 7,776,000봉, 구간 안에서 비교할 수 있는 600초 창은 7,775,400개다. [계획 코드](../src/pipeline.py)의 합성 CSV 용량과 종료일을 포함한 91일 대안은 이번 실측에서 제외했다.

## Xatu mainnet 일별 Parquet

[공개 경로](https://github.com/ethpandaops/xatu-data#querying-public-parquet-files) `https://data.ethpandaops.io/xatu/mainnet/databases/default/{table}/{YYYY}/{M}/{D}.parquet`에 날짜별 HEAD를 보냈다. 월·일 앞에는 0을 붙이지 않았다. 아래 크기는 **HTTP 200 응답의 Content-Length 합계**다. [원장의 일별 표](../data/provenance.md#g0-일별-head-실측)에서 날짜별로 검산할 수 있다.

| 테이블과 공식 스키마 | 확인 시각 (UTC) | HTTP 200 / 요청 | 첫날 (B) | 마지막 날 (B) | 합계 (B) |
|---|---|---:|---:|---:|---:|
| [canonical_beacon_block](https://github.com/ethpandaops/xatu-data/blob/master/schema/canonical_beacon_.md#canonical_beacon_block) | 15:58:32~15:59:59 | 90/90 | 1,920,237 | 1,922,265 | 172,993,207 |
| [mev_relay_proposer_payload_delivered](https://github.com/ethpandaops/xatu-data/blob/master/schema/mev_relay_.md#mev_relay_proposer_payload_delivered) | 16:00:00~16:01:27 | 90/90 | 1,505,991 | 1,388,795 | 137,986,641 |
| [mev_relay_bid_trace](https://github.com/ethpandaops/xatu-data/blob/master/schema/mev_relay_.md#mev_relay_bid_trace) | 16:01:28~16:02:56 | 90/90 | 2,003,847,162 | 1,916,261,294 | 143,634,244,439 |

**실측과 문서의 차이** · 서로 다른 URL 270개 모두 양의 크기를 반환했다. 세 테이블 모두 12월 13일 파일까지 확인했다. [이전 G0 조사](https://github.com/nogie-dev/eth-block-auction-crash/blob/454e567ecae42ebc76d80883c38534a45b605fcb/reports/g0-astra-data-sources.md)에서 14:41:23 UTC에 읽은 카탈로그 종료일은 정규 블록 12월 12일, 전달·입찰 12월 11일이었다. `make plan`의 카탈로그 교집합은 이 과거 기록을 사용한다. 같은 조사에서 기록한 열 수(표 순서대로 34·35·41개)와 일별 파티션 기준(`slot_start_date_time`)도 공개 스키마에서 가져왔다.

**해석 범위** · 파일의 행 수, 실제 스키마, 슬롯별 완전성, 릴레이별 관측률은 HEAD로 판정할 수 없다. 비교군과 분석 창이 위 날짜 범위를 벗어나는 경우도 별도 확인이 필요하다.

**G2 검증 계획** · [결정 Q3·Q4](../docs/decisions.md)에 따라 사건 동결·선정 뒤 다음을 검증한다.

- 예상 슬롯에 finalized 정규 블록을 왼쪽 조인한다. 네트워크·슬롯별 `block_root` 충돌과 `execution_payload_block_hash` 결측을 점검한다. 빈 슬롯은 남기고 미제안과 수집 공백을 구분한다.
- 전달 기록은 네트워크·슬롯과 `execution_payload_block_hash = block_hash`로 연결하고 실행 블록 번호도 대조한다. 릴레이별 관측을 보존하고 정규 블록 집계에서 중복을 제거한다. 미관측을 자체 빌드로 판정하지 않는다.
- 입찰 기록은 같은 네트워크·슬롯·릴레이 안에서 `parent_hash`를 대조한다. 채택 블록 해시만으로 후보를 거르지 않는다. `timestamp_ms`와 수집 시각을 구분하고 `value`의 단위·바이트 순서를 검산한다. 정규 블록 대비 연결 비율은 릴레이·구간별로 따로 보고한다. 관측 범위 밖의 경쟁은 추론하지 않는다.

## Blockscout 영수증과 내부 호출

기존 검사에 지정된 [분석 기간 밖 공개 거래](https://etherscan.io/tx/0x3fb79e94694348e8c08bea037fe507ee267b704fc0a8dd6c54cc1d57a2320d89)로 두 API를 무인증 순차 호출했다. 아래 값은 **성공 응답에서 읽은 헤더 원문**이다. 전체 URL, POST 본문, 크기와 해시는 [공개 응답 기록](../data/provenance.md#공개-응답-기록)에 있다.

| 요청 | 시각 (UTC) | HTTP | 본문 (B) | `x-ratelimit-limit` | `x-ratelimit-remaining` | `x-ratelimit-reset` | `Retry-After` |
|---|---|---:|---:|---:|---:|---:|---|
| [POST /api/eth-rpc](https://docs.blockscout.com/devs/apis/rpc/eth-rpc) · `eth_getTransactionReceipt` | 15:58:11 | 200 | 4,176 | 10 | 9 | 114634 | 없음 |
| [GET /api/v2/transactions/{hash}/internal-transactions](https://eth.blockscout.com/api/v2/transactions/0x3fb79e94694348e8c08bea037fe507ee267b704fc0a8dd6c54cc1d57a2320d89/internal-transactions) | 16:03:47 | 200 | 35,234 | 180 | 179 | 48254 | 없음 |

- **영수증** · 최상위 키는 `id, jsonrpc, result`였다. 영수증 1건의 `transactionHash`가 요청과 일치했다. `result`의 14개 필드는 `blockHash, blockNumber, contractAddress, cumulativeGasUsed, effectiveGasPrice, from, gasUsed, logs, logsBloom, status, to, transactionHash, transactionIndex, type`이었다.
- **로그** · 5건 모두 `address, blockHash, blockNumber, data, logIndex, removed, topics, transactionHash, transactionIndex`를 포함했다.
- **내부 호출** · 최상위 키는 `items, meta, next_page_params`였다. 첫 페이지에 11건이 있었고 `next_page_params`는 `null`이었다. 모든 항목의 13개 필드는 `block_number, created_contract, error, from, gas_limit, index, success, timestamp, to, transaction_hash, transaction_index, type, value`였다.

한도 헤더가 경로별로 달랐다. 단일 표본으로 한도 적용 기간, reset 단위, 지속 가능한 초당 요청 수를 확정할 수 없다. [공식 한도 안내](https://docs.blockscout.com/devs/apis/requests-and-limits)의 인스턴스 기본값과 무료 플랜 수치를 이번 응답에 적용하지 않았다. 부하 시험도 하지 않았다. [결정 Q4](../docs/decisions.md)에 따라 Blockscout은 표본 교차 검증용이다. 페이지가 더 있으면 끝까지 검증하고, 중단된 결과는 결측으로 남긴다.

## 재현과 검증

초기 G0 검사는 DNS 단계에서 중단됐다. 이번에는 네트워크가 허용된 환경에서 Python 3.9.6 표준 라이브러리와 시스템 curl 8.7.1을 사용했다. 추가 패키지를 설치하지 않았다.

| 실행 명령 | 관측 결과 |
|---|---|
| `make probe` (클라이언트 분리 전) | Binance 표본·HEAD 성공. urllib에서 영수증과 첫 정규 블록 HEAD가 HTTP 403을 반환해 같은 호스트의 후속 요청을 중단했다. 별도 내부 호출 GET도 urllib에서 403이었다. |
| `python3 -m src.probe_sources --coverage --curl --source blockscout --source xatu` | 동일한 공개 경로에서 영수증과 Xatu 전 날짜 성공. 내부 호출 GET만 20초 동안 수신 0 B로 시간 초과가 나서 명령은 실패로 종료됐다. |
| `python3 -m src.probe_sources --curl --source internal` | 대기 한도를 60초로 늘려 내부 호출만 재확인했다. `Planned checks 1 failures {}`였다. |
| `make check plan` | 오프라인 합성 테스트 15개 통과. 체크섬 불일치 중단, Xatu HEAD 전용·날짜 범위, 응답 본문 해시·한도 헤더, HTTP 429 중단을 포함한다. |

현재 [Makefile](../Makefile)의 `make probe`는 Binance에 urllib, Blockscout·Xatu에 curl을 쓴다. `make -n probe`로 요청 명령을 확인할 수 있다. 실제 실행은 첫날 ZIP과 표본 API를 다시 받아 본문별 기록을 원장에 추가하고 일별 HEAD 결과를 표준 출력에 남긴다. HTTP 403 원인은 확인되지 않았다. 실패 요청과 중복 확인은 원장에 따로 기록했다.

아래 명령은 네트워크 요청 없이 원장의 일별 날짜와 크기 합계, ZIP 해시와 체크섬 파일 해시 간의 일관성을 검산한다. 체크섬 파일을 기록된 ZIP 해시, 공백 두 칸, 파일명으로 재구성한다. ZIP 본문 자체의 해시는 수집 중 압축 해제 전에 대조했다.

```sh
python3 - <<'PY'
from datetime import timedelta
from hashlib import sha256
from src.probe_sources import CATALOG, FIRST, LAST, LOG, zip_url

ledger = LOG.read_text(encoding="utf-8")
table = ledger.split("<details>", 1)[1].split("</details>", 1)[0]
days = [line.strip("| ").split(" | ") for line in table.splitlines() if line.startswith("| 2026-")]
assert [row[0] for row in days] == [str(FIRST + timedelta(days=i)) for i in range((LAST - FIRST).days)]
for col, name in enumerate(["Binance", *CATALOG], 1):
    sizes = [int(row[col].split(" / ")[1]) for row in days]
    assert min(sizes) > 0
    print(name, len(sizes), sum(sizes))

def first(name):
    return next(line.split(" | ") for line in ledger.splitlines() if line.startswith("| " + name + " | "))

digest = first("ETHUSDT-1s")[4].strip("`")
line = digest + "  " + zip_url(FIRST).split("/")[-1]
assert sha256(line.encode("ascii")).hexdigest() == first("checksum")[4].strip("`")
print("checksum record OK", digest)
PY
```

## G1 인계

[선정기](../src/select_event.py)의 `end_close_utc`는 Binance 종가 시각이다. [G1 초안](../docs/g1-event-freeze.md)의 기준점은 그 다음 초 경계이므로 두 시각은 1 µs 차이가 난다. G1에서 종가 시각과 기준점을 따로 표시하고 경계값을 테스트할 것을 권한다. 이번 작업에서는 선정기와 동결 문서를 변경하지 않았다. [계약](../contracts/02-astra-pipeline.md)에 따라 G1 승인과 Muse 지시 뒤에 전체 가격 파일의 체크섬·결측을 확인하고 사건을 선정한다.
