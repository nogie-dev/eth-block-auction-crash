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

선정 전 `.venv/bin/python -m src.g2_xatu controls`, `.venv/bin/python -m src.g2_coverage --controls-only --fetch-headers` 순으로 수집·검증했다. `.venv/bin/python -m src.g2_coverage --controls-only`로 재확인했다. 비교군의 슬롯 2,400개를 담은 `data/raw/xatu/slots-controls.csv`를 원본과 대조했다. 빈 슬롯 7개 중 11월 27일 슬롯 `15749909`의 Ultra Sound 전달 기록은 정규 블록과 연결할 수 없어 제외했다. 사건일 파일이 로컬에 없는 상태에서 이 결과를 커밋했다.

## 재현 환경

홈서버 CPython 3.9.6, macOS x86_64에서 저장소 안에 가상환경을 만들었다. [PyPI 배포 파일](https://pypi.org/project/pyarrow/21.0.0/#files)과 [잠금 파일](../src/requirements-g2.txt)의 SHA-256을 대조하고 [원장](../data/provenance.md#g2-분석-환경)의 wheel을 로컬에서 설치했다.

```sh
python3 -m venv .venv
.venv/bin/python -m pip --isolated --disable-pip-version-check install --no-index --no-cache-dir --only-binary=:all: --require-hashes --find-links=.venv/wheels -r src/requirements-g2.txt
.venv/bin/python -m pip --isolated --disable-pip-version-check check
```

`pip check`는 의존성 오류가 없었고 `pip freeze` 결과는 `pyarrow==21.0.0`이었다. 새 환경에서 PyPI로 직접 설치할 때는 `--no-index`와 `--find-links=.venv/wheels`를 빼고 실행한다.
