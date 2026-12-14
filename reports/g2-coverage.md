# G2 구간별 정규 블록과 릴레이 전달 기록

## 수집 전 정한 범위와 선정 기준

[확정 기준점](g1-event-selection.md)은 `2026-12-04T22:48:49Z`다. [동결 규칙](../docs/g1-event-freeze.md)에 따라 각 UTC 날짜의 `[21:48:49, 23:48:49)`에 시작하는 슬롯을 쓴다. [메인넷 genesis_time](https://github.com/eth-clients/mainnet/blob/main/README.md)과 [슬롯 길이](https://github.com/ethereum/consensus-specs/blob/master/configs/mainnet.yaml)에서 슬롯 시작 Unix 초를 `1606824023 + 12 × slot`으로 계산한다. 정규 블록 행이 없는 슬롯은 남기고 블록 통계에서 뺀다.

**주 릴레이의 두 관측 기준** · 이번 G2 지시의 선정 자료는 `delivered`다. 비교군 4개 구간의 정규 블록 수를 합쳐 분모로 삼고, 각 릴레이의 전달 기록에서 같은 슬롯과 정규 실행 블록 해시가 확인된 슬롯 수를 분자로 삼는다. [Q4 중복 제거 규칙](g0-fable-methodology.md#q4-xatu-테이블-조인-키-정규-블록-결측-슬롯)을 적용한 뒤 릴레이마다 슬롯당 한 번만 센다. 이 관측률이 가장 높은 릴레이를 G2 전달 기준 주 릴레이로 선정한다. 동률이면 임의로 고르지 않는다. 비교일 자료만으로 먼저 선정하고 사건일 파일을 받는다.

[결정 Q3](../docs/decisions.md)의 경쟁 분석용 관측률은 정규 해시가 **입찰 기록**에 나타난 비율이다. 전달 기록만으로 이를 계산할 수 없다. 이번 단계에서는 입찰 파일을 받지 않으므로 Q3 기준 확정은 보류한다. 두 기준의 차이는 사건일 입찰을 열기 전에 해소해야 한다. 관측률은 Xatu가 수집한 범위에 한정한다.

## 재현 환경

홈서버 CPython 3.9.6, macOS x86_64에서 저장소 안에 가상환경을 만들었다. [PyPI 배포 파일](https://pypi.org/project/pyarrow/21.0.0/#files)과 [잠금 파일](../src/requirements-g2.txt)의 SHA-256을 대조하고 [원장](../data/provenance.md#g2-분석-환경)의 wheel을 로컬에서 설치했다.

```sh
python3 -m venv .venv
.venv/bin/python -m pip --isolated --disable-pip-version-check install --no-index --no-cache-dir --only-binary=:all: --require-hashes --find-links=.venv/wheels -r src/requirements-g2.txt
.venv/bin/python -m pip --isolated --disable-pip-version-check check
```

`pip check`는 의존성 오류가 없었고 `pip freeze` 결과는 `pyarrow==21.0.0`이었다. 새 환경에서 PyPI로 직접 설치할 때는 `--no-index`와 `--find-links=.venv/wheels`를 빼고 실행한다.
