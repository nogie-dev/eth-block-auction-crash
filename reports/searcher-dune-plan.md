# G3 확장 · Dune 보완 및 대조 목록

[확장 브리프](../docs/g3-extension-brief.md)와 [계약](../contracts/05-astra-extension.md)에 따른 실행 전 목록이다. 쿼리 결과는 아직 없다. 보관 원본의 전체 구간을 다시 내려받지 않는다.

## Muse에게 전달 · Dune 실행 중단

seo가 쿼리 실행 권한이 있는 계정으로 직접 로그인해야 한다. 이 작업 환경에는 인증된 Dune 실행 연결이 없다. [Dune 인증 문서](https://dune.com/docs/api-reference/overview/authentication)와 [SQL 실행 문서](https://dune.com/docs/api-reference/executions/endpoint/execute-sql)에 따라 계정의 실행 권한까지 확인해야 한다. 이 단계에서 멈췄다. 로그인 세션 생성, 키 수신, Dune 쿼리 실행, 크레딧 사용은 없었다. 키·비밀번호는 채팅이나 저장소로 전달하지 않는다.

가장 먼저 대조할 값은 [지정 Safe의 2025년 미관측 구간](searcher-builder-relationship.md)과 [2026년 주요 실행 주소 입금](searcher-market-structure.md)이다. 연도 표기는 사건 구간을 가리키며 연간 합계는 확인되지 않았다. [사후 사례의 밀리초 복원 범위](auction-microstructure.md)는 기존 릴레이 자료로 확인했다.

## 보관 자료와 결측

- [수집 원장](../data/provenance.md)과 [블록 표](../data/derived/block-metrics.csv)에 사건일·비교일의 거래, 트레이스, 로그와 수수료 수취 주소(FR), 전달 기록이 있다. 청산은 [동결 목록](../data/liquidation-allowlist.json)과 [Q1](../docs/decisions.md)으로 다시 판정한다. 실행 주소는 [선행 코드의 entry_contract](../prior-2025-1010/deepen.py#L88)와 같은 최상위 거래 목적지다. 송신자, 내부 ETH 이체 주소, FR, 공개키 집합은 각각 보존한다.
- [선행 100블록](../prior-2025-1010/cohort100.csv)은 23549919–23550018이다. [원장](../data/provenance.md)의 23549000 파티션이 포함하는 범위는 23549919–23549999이다. 23550000–23550018의 실행 원본이 빠져 있다. 이 구간의 Safe 수취액은 미확정이다. 과거 로그의 대체 영수증은 [회귀 두 블록](g3-block-metrics.md#2025-10-10-회귀-검증)에 한정된다.
- 주소별 역할, 공통 운영자, 독점 계약, 비공개 주문 경로는 보관 트레이스만으로 확정할 수 없다. 사업자별 집계와 Safe의 유출 목적 분류는 보류한다.
- 밀리초 입찰은 [기존 Xatu 입찰과 전달 원본](g2-coverage.md)을 릴레이별로 확인한다. 실행 거래 시각으로 릴레이 시각을 대체하지 않는다.

## Dune 실행 순서

| 순서 | 질문과 범위 | 요청 결과와 대조 기준 |
|---|---|---|
| A | 선행 표본의 누락분 23550000–23550018에서 지정 Safe에 실제로 도착한 ETH가 있는가 | 블록별 정규 해시·FR, 성공 거래의 해시·송신자·목적지·금액, Safe 도착 경로와 그 상위 호출, 실패 여부를 조회한다. 블록 목록에 왼쪽 결합하고 원본 커버리지를 별도로 확인해 관측 0과 결측을 구분한다. |
| B | [브리프](../docs/g3-extension-brief.md)의 Safe 주소에 대한 직접·경유 수취액이 재현되는가 | 2025년 보유 구간과 [사건 집중 구간](g3-results.md)의 Safe 수취 거래만 조회한다. 최상위 호출을 한 번만 세고 실패한 상위 호출을 제외한다. 일반 이체와 SELFDESTRUCT를 분리해 최종 도착 경로별 wei를 대조한다. 제안자 지급 대조와 C1 구분은 기존 전달 자료를 결합한다. |
| C | 주요 실행 주소의 청산 건수, 직접 지급, 상대 FR이 재현되는가 | 사건 집중 구간에서 해당 주소가 최상위 목적지인 거래만 뽑는다. 허용 주소·topic0으로 넓은·좁은 L1을 각각 판정한다. 거래별 성공한 FR 수취액을 먼저 합산하고 이벤트에 중복 결합하지 않는다. 해시, 블록 내 인덱스, 송신자, FR, wei를 대조한다. |
| D | 라벨의 출처와 사건 시점 유효성을 확인할 수 있는가 | 위 거래의 실행 주소, 직접 이체 주소, FR, Safe 및 경유 주소에 한해 Ethereum 라벨, 생성 거래, 배포자, 출처와 갱신 시점을 조회한다. 별도 근거가 없는 사업자는 Unknown으로 둔다. 주소 라벨에서 릴레이 공개키의 소유자를 추정하지 않는다. |
| E | 선행 표본 전체에 좁은 정의를 적용할 수 있는가 | 회귀 검증 외 블록의 Aave V3 Core 및 Comet USDC·USDT 로그와 해당 거래의 FR 입금만 보완한다. 선행 표의 거래 수와 대조하고 사건일과 분리한다. |
| F | 사건 집중 구간에서 블록 전체의 직접 입금·우선순위 수수료가 재현되는가 | 정규 블록의 FR, base fee, 성공 이체와 전체 거래의 실효 가스 가격·사용량을 조회한다. 블록별 Dep·P와 합산 V를 [동결 표](../data/derived/block-metrics.csv)에 대조한다. |
| G | 사건 전 평시의 실행 주소와 FR 조합은 어떠한가 | [직전 28일](../docs/decisions.md)의 블록 점유율, 직접 입금 거래·금액의 주소 쌍별 집계, V 분포를 요청한다. 기존 비교 구간은 중복 적재하지 않는다. |
| H | 구간 외 주요 주소의 이력은 어디까지 확인되는가 | 주요 실행 주소의 생성·배포와 과거 활동, 지정 Safe 및 공개 환급 경로의 기간별 입출금을 따로 요청한다. 연간 대조가 필요한 경우에만 연도별 자료의 양 끝 경계와 결측부터 확인한다. |

A–C는 거래 해시와 블록 해시를 키로 삼는다. 트레이스는 경로까지 대조한다. FR 유출과 중간 주소에서 보낸 ETH를 더하지 않는다. 시간·블록 경계는 UTC와 정규 블록 번호로 제한한다. 결과를 받으면 쿼리 본문·URL, 실행 시각 UTC, 행 수, SHA-256을 [원장](../data/provenance.md)에 기록한다. 로그인은 seo가 직접 처리하고 유료 실행은 사전 승인 대상이다.

후보 테이블은 실행 자료의 경우 `ethereum.blocks`, `ethereum.transactions`, `ethereum.traces`, `ethereum.logs`, `ethereum.creation_traces`이고 라벨은 `labels.addresses`, `labels.owner_addresses`, `labels.owner_details`다. Fable 방법론 초안(커밋 `9bfd634` §7)의 후보로, 계정에서 스키마와 비용을 확인한 뒤 실행한다.

## 로컬 검증 기록

| 명령 | 결과 |
|---|---|
| `make ext-evidence-verify` | 거래·블록·Safe 경로 CSV 5개 일치 |
| `make ext-market-verify` | 집계 CSV 8개와 보고서 2개 일치 |
| `make ext-auction-verify` | 입찰 범위 CSV 3개와 보고서 1개 일치. 지정 6개 블록의 채택값과 전달값 차이 합계 0 wei |
| `make check` | 테스트 72개 통과 |
