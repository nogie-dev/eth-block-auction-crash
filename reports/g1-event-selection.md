# G1 사건 선정

## 실측 실행 전 확인

[승인된 규칙](../docs/g1-event-freeze.md)과 [G0 인계](g0-astra-data-sources.md#g1-인계)를 대조했다. `origin/main`의 `1fa5810`에 [Binance·Blockscout 실측과 Xatu HEAD 확인](g0-astra-data-sources.md)이 포함돼 있다.

**시각 표기 불일치** · 기존 선정기의 `stop_exclusive_utc`는 모든 사건에 탐색 종료 인자 `--stop`을 넣었다. 합성 봉으로 이를 재현했다. 동결한 기준점은 최저 수익률 창의 종료 경계이고, [결정 D1](../docs/decisions.md)과 G0 인계에 따라 마지막 봉의 `end_close_utc` 바로 다음 마이크로초다. 실측 전에 이 출력만 바로잡고 탐색 종료는 `search_stop_exclusive_utc`로 분리했다. 입력과 창의 구성, 수익률 계산, 순위와 동률 처리는 그대로다.

**첫 창 검산** · 동결 문서에 첫 종료 경계로 적힌 `2026-09-15T00:10:00Z`는 [합성 테스트](../src/tests/test_select_event.py)에서 첫 비교의 끝 봉이 **열리는 시각**이다. 첫 종가 `00:00:00.999999Z`와 600초 뒤 종가 `00:10:00.999999Z`를 비교하면 종료 경계는 `00:10:01Z`다. `00:10:00Z`에 끝내려면 전날 `23:59:59.999999Z` 종가가 필요해 구간 밖 봉을 금지한 규칙과 충돌한다. 전날 봉을 추가하거나 비교 간격을 바꾸지 않았다.

**제도 변화 확인** · 사건 후보와 비교군의 가능한 전체 범위(UTC 2026-08-17 23시부터 2026-12-14 01시까지)를 대상으로 공개 문헌을 확인했다. [메인넷 포크·블롭 일정](https://github.com/ethereum/consensus-specs/blob/master/configs/mainnet.yaml)에서 이 기간의 활성화는 없었다. [재단의 Glamsterdam 공지](https://blog.ethereum.org/2026/12/01/glamsterdam-hoodi-reschedule)는 테스트넷에 해당한다. [EIP-7935](https://eips.ethereum.org/EIPS/eip-7935)의 블록 가스 한도 기본값은 6천만이다. [메인넷 표본 조사](https://blog.stake.fish/ethereum-gas-limit-history/)와 [Ethereum Institutional의 현황 표](https://www.ethereuminstitutional.org/insights/state-of-the-ledger/pdf#page=13)에서도 이 수준의 변경은 확인되지 않았다. 블록별 실제 한도 편차는 이 문헌 점검으로 판정할 수 없다.
