# G1 사건 선정

**기준점은 `2026-12-04T22:48:49.000000Z`이다**(한국 시각 2026-12-05 07:48:49). Binance 현물 ETHUSDT의 10분 단순 수익률 최솟값은 **−9.47866033%**였다. 최솟값을 기록한 창은 하나였다.

## 선정 결과

| 항목 | 값 | 근거 |
|---|---|---|
| 기준점 `stop_exclusive_utc` | `2026-12-04T22:48:49.000000Z` | 종료 종가 직후의 초 경계 |
| 시작 종가 시각 `start_close_utc` | `2026-12-04T22:38:48.999999Z` | Binance 관측 |
| 종료 종가 시각 `end_close_utc` | `2026-12-04T22:48:48.999999Z` | Binance 관측 |
| 시작 가격 → 종료 가격 | 1497.68000000 → 1355.72000000 USDT/ETH | Binance 관측 |
| 최저 단순 수익률 | `-3549/37442` ≈ `-0.094786603279739330` | 두 종가의 비율에서 1을 뺀 값. 소수는 반올림 |
| 탐색 범위 (봉 시가 시각, UTC) | `[2026-09-15T00:00:00Z, 2026-12-14T00:00:00Z)` | [동결 규칙](../docs/g1-event-freeze.md) |
| 평가 창 수 `windows` | 7,775,400개 | 7,776,000봉, 600초 간격, 매초 평가 |
| 최솟값 개수 `minimum_count` | 1개, 추가 동률 0개 | `--ties earliest` |

**원본 대조** · `ETHUSDT-1s-2026-12-04.zip`의 CSV 제81,529행과 제82,129행에서 종가와 시각을 다시 읽었다. 두 종가로 계산한 분수와 종료 경계가 선정기 출력과 일치했다.

## 실측 실행 전 확인

[승인된 규칙](../docs/g1-event-freeze.md)과 [G0 인계](g0-astra-data-sources.md#g1-인계)를 대조했다. `origin/main`의 `1fa5810`에 [Binance·Blockscout 실측과 Xatu HEAD 확인](g0-astra-data-sources.md)이 포함돼 있다.

**시각 표기 불일치** · 기존 선정기의 `stop_exclusive_utc`는 모든 사건에 탐색 종료 인자 `--stop`을 넣었다. 합성 봉으로 이를 재현했다. 동결한 기준점은 최저 수익률 창의 종료 경계이고, [결정 D1](../docs/decisions.md)과 G0 인계에 따라 마지막 봉의 `end_close_utc` 바로 다음 마이크로초다. 실측 전에 이 출력만 바로잡고 탐색 종료는 `search_stop_exclusive_utc`로 분리했다. 입력과 창의 구성, 수익률 계산, 순위와 동률 처리는 그대로다.

**첫 창 검산** · 동결 문서에 첫 종료 경계로 적힌 `2026-09-15T00:10:00Z`는 [합성 테스트](../src/tests/test_select_event.py)에서 첫 비교의 끝 봉이 **열리는 시각**이다. 첫 종가 `00:00:00.999999Z`와 600초 뒤 종가 `00:10:00.999999Z`를 비교하면 종료 경계는 `00:10:01Z`다. `00:10:00Z`에 끝내려면 전날 `23:59:59.999999Z` 종가가 필요해 구간 밖 봉을 금지한 규칙과 충돌한다. 전날 봉을 추가하거나 비교 간격을 바꾸지 않았다.

**제도 변화 확인** · 사건 후보와 비교군의 가능한 전체 범위(UTC 2026-08-17 23시부터 2026-12-14 01시까지)를 대상으로 공개 문헌을 확인했다. [메인넷 포크·블롭 일정](https://github.com/ethereum/consensus-specs/blob/master/configs/mainnet.yaml)에서 이 기간의 활성화는 없었다. [재단의 Glamsterdam 공지](https://blog.ethereum.org/2026/12/01/glamsterdam-hoodi-reschedule)는 테스트넷에 해당한다. [EIP-7935](https://eips.ethereum.org/EIPS/eip-7935)의 블록 가스 한도 기본값은 6천만이다. [메인넷 표본 조사](https://blog.stake.fish/ethereum-gas-limit-history/)와 [Ethereum Institutional의 현황 표](https://www.ethereuminstitutional.org/insights/state-of-the-ledger/pdf#page=13)에서도 메인넷 가스 한도 수준의 변화는 확인되지 않았다. 블록별 실제 한도 편차는 이 문헌 점검으로 판정할 수 없다.

## 가격 입력과 검증

[원장](../data/provenance.md#g1-binance-현물-ethusdt-1초봉)에는 각 GET의 URL, 수집 완료 시각(UTC), 응답 크기, 행 수와 SHA-256이 있다. `2026-12-14T16:17:20Z`부터 `2026-12-14T16:18:44Z`까지 [Binance 일별 현물 자료](https://data.binance.vision/?prefix=data/spot/daily/klines/ETHUSDT/1s/)만 받았다. 원본은 Git에서 제외한 `data/raw/binance/`에 저장했다. 입찰·릴레이·Xatu 본문은 수집하지 않았다.

| 명령 | 관측·검산 결과 |
|---|---|
| `python3 -m src.g1_prices --download` | 일별 ZIP 90개(180,910,764 B), CHECKSUM 90개(8,190 B). 90일 모두 파일명과 SHA-256 일치 |
| `python3 -m src.g1_prices` | 오프라인 재검사 통과. 매일 86,400행, 합계 7,776,000행. 결측·중복·역순 각 0건. 보간 없음 |
| `python3 -m unittest discover -s src/tests` | 실측 선정 직전 합성 테스트 19개 통과 |

**입력 ZIP 목록의 SHA-256** · `0922a1371d242a942ba5de93de44aeb3e48b00fe075611c043a6dcc1d6a6b8b6`. 날짜순으로 각 ZIP의 소문자 해시, 공백 두 칸, 파일명, LF를 연결해 계산했다. 다음 명령으로도 동일한 값을 얻었다.

```sh
(cd data/raw/binance && LC_ALL=C shasum -a 256 ETHUSDT-1s-*.zip | shasum -a 256)
```

## 실행 기록

`2f4b67a`에서 시각 출력을 검증했고, `fbb181a`에서 가격 검사기를 추가했다. 원장 커밋 `d7950f3`에서 [선정기](../src/select_event.py)를 실측 자료에 한 번 실행했다. 선정기 파일 SHA-256은 `b8a7290edd1ccd318ba2d5c07908d37fdf7d489af1f3ff138eca6752f6bb3430`이다.

<details>
<summary>실행 명령 전문 (날짜순 ZIP 90개)</summary>

```sh
python3 src/select_event.py --start 2026-09-15T00:00:00Z --stop 2026-12-14T00:00:00Z \
  --ties earliest data/raw/binance/ETHUSDT-1s-2026-09-15.zip \
  data/raw/binance/ETHUSDT-1s-2026-09-16.zip \
  data/raw/binance/ETHUSDT-1s-2026-09-17.zip \
  data/raw/binance/ETHUSDT-1s-2026-09-18.zip \
  data/raw/binance/ETHUSDT-1s-2026-09-19.zip \
  data/raw/binance/ETHUSDT-1s-2026-09-20.zip \
  data/raw/binance/ETHUSDT-1s-2026-09-21.zip \
  data/raw/binance/ETHUSDT-1s-2026-09-22.zip \
  data/raw/binance/ETHUSDT-1s-2026-09-23.zip \
  data/raw/binance/ETHUSDT-1s-2026-09-24.zip \
  data/raw/binance/ETHUSDT-1s-2026-09-25.zip \
  data/raw/binance/ETHUSDT-1s-2026-09-26.zip \
  data/raw/binance/ETHUSDT-1s-2026-09-27.zip \
  data/raw/binance/ETHUSDT-1s-2026-09-28.zip \
  data/raw/binance/ETHUSDT-1s-2026-09-29.zip \
  data/raw/binance/ETHUSDT-1s-2026-09-30.zip \
  data/raw/binance/ETHUSDT-1s-2026-10-01.zip \
  data/raw/binance/ETHUSDT-1s-2026-10-02.zip \
  data/raw/binance/ETHUSDT-1s-2026-10-03.zip \
  data/raw/binance/ETHUSDT-1s-2026-10-04.zip \
  data/raw/binance/ETHUSDT-1s-2026-10-05.zip \
  data/raw/binance/ETHUSDT-1s-2026-10-06.zip \
  data/raw/binance/ETHUSDT-1s-2026-10-07.zip \
  data/raw/binance/ETHUSDT-1s-2026-10-08.zip \
  data/raw/binance/ETHUSDT-1s-2026-10-09.zip \
  data/raw/binance/ETHUSDT-1s-2026-10-10.zip \
  data/raw/binance/ETHUSDT-1s-2026-10-11.zip \
  data/raw/binance/ETHUSDT-1s-2026-10-12.zip \
  data/raw/binance/ETHUSDT-1s-2026-10-13.zip \
  data/raw/binance/ETHUSDT-1s-2026-10-14.zip \
  data/raw/binance/ETHUSDT-1s-2026-10-15.zip \
  data/raw/binance/ETHUSDT-1s-2026-10-16.zip \
  data/raw/binance/ETHUSDT-1s-2026-10-17.zip \
  data/raw/binance/ETHUSDT-1s-2026-10-18.zip \
  data/raw/binance/ETHUSDT-1s-2026-10-19.zip \
  data/raw/binance/ETHUSDT-1s-2026-10-20.zip \
  data/raw/binance/ETHUSDT-1s-2026-10-21.zip \
  data/raw/binance/ETHUSDT-1s-2026-10-22.zip \
  data/raw/binance/ETHUSDT-1s-2026-10-23.zip \
  data/raw/binance/ETHUSDT-1s-2026-10-24.zip \
  data/raw/binance/ETHUSDT-1s-2026-10-25.zip \
  data/raw/binance/ETHUSDT-1s-2026-10-26.zip \
  data/raw/binance/ETHUSDT-1s-2026-10-27.zip \
  data/raw/binance/ETHUSDT-1s-2026-10-28.zip \
  data/raw/binance/ETHUSDT-1s-2026-10-29.zip \
  data/raw/binance/ETHUSDT-1s-2026-10-30.zip \
  data/raw/binance/ETHUSDT-1s-2026-10-31.zip \
  data/raw/binance/ETHUSDT-1s-2026-11-01.zip \
  data/raw/binance/ETHUSDT-1s-2026-11-02.zip \
  data/raw/binance/ETHUSDT-1s-2026-11-03.zip \
  data/raw/binance/ETHUSDT-1s-2026-11-04.zip \
  data/raw/binance/ETHUSDT-1s-2026-11-05.zip \
  data/raw/binance/ETHUSDT-1s-2026-11-06.zip \
  data/raw/binance/ETHUSDT-1s-2026-11-07.zip \
  data/raw/binance/ETHUSDT-1s-2026-11-08.zip \
  data/raw/binance/ETHUSDT-1s-2026-11-09.zip \
  data/raw/binance/ETHUSDT-1s-2026-11-10.zip \
  data/raw/binance/ETHUSDT-1s-2026-11-11.zip \
  data/raw/binance/ETHUSDT-1s-2026-11-12.zip \
  data/raw/binance/ETHUSDT-1s-2026-11-13.zip \
  data/raw/binance/ETHUSDT-1s-2026-11-14.zip \
  data/raw/binance/ETHUSDT-1s-2026-11-15.zip \
  data/raw/binance/ETHUSDT-1s-2026-11-16.zip \
  data/raw/binance/ETHUSDT-1s-2026-11-17.zip \
  data/raw/binance/ETHUSDT-1s-2026-11-18.zip \
  data/raw/binance/ETHUSDT-1s-2026-11-19.zip \
  data/raw/binance/ETHUSDT-1s-2026-11-20.zip \
  data/raw/binance/ETHUSDT-1s-2026-11-21.zip \
  data/raw/binance/ETHUSDT-1s-2026-11-22.zip \
  data/raw/binance/ETHUSDT-1s-2026-11-23.zip \
  data/raw/binance/ETHUSDT-1s-2026-11-24.zip \
  data/raw/binance/ETHUSDT-1s-2026-11-25.zip \
  data/raw/binance/ETHUSDT-1s-2026-11-26.zip \
  data/raw/binance/ETHUSDT-1s-2026-11-27.zip \
  data/raw/binance/ETHUSDT-1s-2026-11-28.zip \
  data/raw/binance/ETHUSDT-1s-2026-11-29.zip \
  data/raw/binance/ETHUSDT-1s-2026-11-30.zip \
  data/raw/binance/ETHUSDT-1s-2026-12-01.zip \
  data/raw/binance/ETHUSDT-1s-2026-12-02.zip \
  data/raw/binance/ETHUSDT-1s-2026-12-03.zip \
  data/raw/binance/ETHUSDT-1s-2026-12-04.zip \
  data/raw/binance/ETHUSDT-1s-2026-12-05.zip \
  data/raw/binance/ETHUSDT-1s-2026-12-06.zip \
  data/raw/binance/ETHUSDT-1s-2026-12-07.zip \
  data/raw/binance/ETHUSDT-1s-2026-12-08.zip \
  data/raw/binance/ETHUSDT-1s-2026-12-09.zip \
  data/raw/binance/ETHUSDT-1s-2026-12-10.zip \
  data/raw/binance/ETHUSDT-1s-2026-12-11.zip \
  data/raw/binance/ETHUSDT-1s-2026-12-12.zip \
  data/raw/binance/ETHUSDT-1s-2026-12-13.zip
```

</details>

<details>
<summary>선정기 표준 출력 원문</summary>

```json
{"bars": 7776000, "end_close_utc": "2026-12-04T22:48:48.999999Z", "end_price": "1355.72000000", "first_open_utc": "2026-09-15T00:00:00.000000Z", "market": "Binance spot ETHUSDT", "minimum_count": 1, "search_stop_exclusive_utc": "2026-12-14T00:00:00.000000Z", "simple_return_exact": "-3549/37442", "start_close_utc": "2026-12-04T22:38:48.999999Z", "start_price": "1497.68000000", "stop_exclusive_utc": "2026-12-04T22:48:49.000000Z", "tie_policy": "earliest", "window_seconds": 600, "windows": 7775400}
```

</details>

<details>
<summary>선정기를 재실행하지 않고 두 종가로 검산하는 명령과 출력</summary>

```sh
python3 - <<'PY'
import csv
from decimal import Decimal, getcontext
from fractions import Fraction
from pathlib import Path
from zipfile import ZipFile
from io import TextIOWrapper
from datetime import datetime, timezone

path = Path("data/raw/binance/ETHUSDT-1s-2026-12-04.zip")
def utc(micros):
    seconds, sub = divmod(micros, 1_000_000)
    return datetime.fromtimestamp(seconds, timezone.utc).replace(microsecond=sub).strftime("%Y-%m-%dT%H:%M:%S.%fZ")

with ZipFile(path) as archive, archive.open(path.with_suffix(".csv").name) as raw:
    points = [(int(row[6]), Decimal(row[4]))
              for n, row in enumerate(csv.reader(TextIOWrapper(raw, encoding="ascii")), start=1)
              if n in (81529, 82129)]
(t0, p0), (t1, p1) = points
assert t1 - t0 == 600_000_000
print(utc(t0), p0, utc(t1), p1, utc(t1 + 1))
r = Fraction(p1) / Fraction(p0) - 1
getcontext().prec = 50
d = Decimal(r.numerator) / r.denominator
print(r, format(d, ".18f"), format(d, ".8%"))
PY
```

```text
2026-12-04T22:38:48.999999Z 1497.68000000 2026-12-04T22:48:48.999999Z 1355.72000000 2026-12-04T22:48:49.000000Z
-3549/37442 -0.094786603279739330 -9.47866033%
```

</details>

`make check` 결과는 Python 3.9.6에서 합성 테스트 19개 통과였다.
