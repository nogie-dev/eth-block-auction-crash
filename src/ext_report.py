"""Numerical reports for Tasks 1–2. Format only observed records and computed summaries."""
from collections import Counter
from decimal import Decimal
from fractions import Fraction as F
from statistics import mean

from src.ext_evidence import ENTRY, SAFE
from src.g3_report import table
from src.g3_windows import ETH, SCOPES, number

KR = {"broad": "넓은", "narrow": "좁은"}
REPRO = """## 재현과 검증

[수집 원장](../data/provenance.md)의 보관 원본과 [고정 환경](../src/requirements-g2.txt)으로 실행한다. 원본 검증은 입력 해시·행 수, 블록 해시, 거래·트레이스·로그 및 [동결 표](../data/derived/block-metrics.csv)의 건수와 wei를 대조한다. 저장소의 CSV만 있는 환경에서는 `make ext-market`부터 실행한다. 검증 명령은 결과 파일을 바이트 단위로 비교한다.

```sh
make ext-evidence
make ext-evidence-verify
make ext-market
make ext-market-verify
make check
```

[거래 단위 근거](../data/derived/searcher-l1-txs.csv) · [Dune 대조 결과](searcher-dune-results.md) · [정의](../docs/decisions.md)
"""


def pct(x):
    return "—" if x is None else f"{Decimal(number(x, 24))*100:,.4f}%"


def dec(x):
    return "—" if x is None else f"{Decimal(number(x, 24)):.6f}"


def eth(wei):
    return f"{Decimal(number(wei, 24))/ETH:,.6f}"


def short(address):
    return f"`{address[:8]}…{address[-6:]}`" if address else "—"


def focus(out, name, scope="broad"):
    return [r for r in out[name] if r["period"] == "focus" and r["window"] == "event"
            and r["definition"] == scope]


def market_report(out):
    doc = ["# Searcher 구조 · 실행 주소별 청산 거래와 직접 입금\n"]
    put = doc.append
    put("**사건 집중 구간**은 [기준점](../docs/g1-event-freeze.md) 2026-12-04 22:48:49 UTC 전후 10분이다. "
        "표본은 정규 블록의 L1 거래 전체다. 각 거래를 [선행 코드](../prior-2025-1010/deepen.py#L88)의 "
        "최상위 목적지 `tx.to`로 묶었다. 허용 프로토콜 직접 호출은 송신 주소, 생성 거래는 생성 주소를 쓴다. "
        "원래 목적지는 거래 표에 남겼다. 공용 인프라 라벨 검증과 사업자 귀속은 보류했다.\n")
    put("## 주요 실행 주소 재검증\n")
    put(f"대상은 `{ENTRY}`다. [브리프의 예비치](../docs/g3-extension-brief.md)와 같은 자릿수에서 대조했다. "
        "직접 입금은 같은 거래에서 블록 수수료 수취 주소(FR)에 도착한 성공한 ETH 이체의 합이다. "
        "실행 주소가 직접 보낸 금액도 이체별로 따로 계산했다. 청산 외 동작의 몫은 분리하지 않았다.\n")
    rows = []
    for scope in SCOPES:
        r, = [t for t in focus(out, "searcher-contract-metrics", scope) if t["entry_contract"] == ENTRY]
        rows.append([KR[scope], r["l1_tx"], r["blocks"], r["senders"], r["fee_recipients"],
                     eth(r["deposit_wei"]), eth(r["entry_sent_wei"]), pct(r["deposit_share"])])
        if scope == "broad":
            actual = [r[k] for k in ("l1_tx", "blocks", "senders", "fee_recipients")]
            actual += [round(r["deposit_eth"], 2), round(Decimal(number(r["deposit_share"]))*100, 2)]
            expected = [62, 20, 19, 2, Decimal("1212.40"), Decimal("59.12")]
            matches = " · ".join(f"{name} {a} {'일치' if a == b else '불일치'}"
                                 for name, a, b in zip(("거래", "블록", "송신 주소", "FR", "ETH", "비중(%)"),
                                                       actual, expected))
    table(doc, ["정의", "거래", "블록", "송신 주소", "FR", "거래별 입금 (ETH)", "실행 주소 발신 (ETH)", "L1 입금 비중"], rows)
    put(f"**넓은 정의 대조** · {matches}\n")
    put("## 사건과 비교일의 집중도\n")
    put("L1은 허용 주소와 topic0이 일치하는 청산 실행 이벤트가 나온 거래다. 같은 거래는 여러 이벤트가 있어도 한 번만 센다. "
        "좁은 정의는 Aave V3 Core와 Comet USDC·USDT다. 날짜별로 동일 UTC 시각을 적용했다. "
        "시간 구간은 시작 포함, 끝 제외다. 집중과 전체 구간, 두 정의는 각각 따로 계산한다.\n")
    put("아래 표는 청산 실행 거래(U1)의 관측 범위다. 상위 주소 비중은 L1 거래의 FR 직접 입금액 기준이다. "
        "HHI는 백분율 점유율의 제곱합이며 0–10,000 척도다. 유효 단위 수는 10,000 ÷ HHI다. "
        "블록 기준 점유율의 분모는 각 주소가 등장한 블록 수의 합이다. 지니계수는 주소 쌍별 절대차 합을 주소 수 × 총량 × 2로 나눈 값이다. "
        "L1 거래가 있고 입금액이 0인 주소를 포함했다. 분모가 0이면 —로 표시한다.\n")
    for period, label in (("focus", "집중 ±10분"), ("full", "전체 ±60분")):
        put(f"### {label}\n")
        table(doc, ["UTC", "정의", "거래", "주소", "입금 ETH", "상위 1개", "상위 3개", "입금 HHI", "입금 지니", "거래 HHI"],
              [[r["date_utc"], KR[r["definition"]], r["l1_tx"], r["contracts"], eth(r["deposit_wei"]),
                pct(r["top1_deposit"]), pct(r["top3_deposit"]), dec(r["hhi_deposit"]),
                dec(r["gini_deposit"]), dec(r["hhi_tx"])]
               for r in out["searcher-concentration"] if r["period"] == period])
    put("## 평시 비교와 표본 점검\n")
    put("평시 비교는 청산 여부와 무관하게 FR에 직접 입금한 거래 전체(U2)를 쓴다. "
        "각 비교일에서 계산한 뒤 네 주를 같은 가중치로 평균했다. 대괄호는 주별 최솟값과 최댓값이다. "
        "Dep는 직접 입금이며 Tip은 Dep와 거래별 우선순위 수수료의 합이다. 전체 거래(U3)의 Tip 합계는 V다.\n")
    data = []
    for period, label in (("focus", "집중"), ("full", "전체")):
        event, *controls = [r for r in out["searcher-u2-comparison"] if r["period"] == period]
        for key, name in (("tx", "U2 거래"), ("units", "U2 주소"), ("hhi_deposit", "U2 Dep HHI"),
                          ("hhi_tip", "U2 Tip HHI"), ("gini_deposit", "U2 Dep 지니"), ("u3_tx", "U3 거래")):
            values = [F(r[key]) for r in controls]
            data.append([label, name, f"{float(event[key]):,.4f}", f"{float(mean(values)):,.4f}",
                         f"[{float(min(values)):,.4f}–{float(max(values)):,.4f}]"])
    table(doc, ["구간", "지표", "사건", "비교 평균", "비교 범위"], data)
    put("[거래별 Dep·수수료](../data/derived/searcher-payments.csv) · "
        "[주별 U2 비교와 U3 분모](../data/derived/searcher-u2-comparison.csv) · "
        "[집중 구간 L1 입금 최대 거래 또는 최대 블록 제외](../data/derived/searcher-concentration-sensitivity.csv)\n")
    put("## 사건 집중 구간의 입금 상위 실행 주소\n")
    put("입금액 내림차순, 동액은 주소 오름차순이다. 위치는 정규 블록의 0부터 시작하는 거래 인덱스다. "
        "상대 위치는 인덱스 ÷ (블록 전체 거래 수 − 1)의 거래별 산술평균이다.\n")
    table(doc, ["정의", "실행 주소", "거래", "블록", "입금 ETH", "입금 비중", "첫 거래 수", "위치 중앙값", "평균 상대 위치"],
          [[KR[scope], short(t["entry_contract"]), t["l1_tx"], t["blocks"], eth(t["deposit_wei"]),
            pct(t["deposit_share"]), t["first_tx"], float(t["median_tx_index"]), pct(t["mean_position"])]
           for scope in SCOPES for t in focus(out, "searcher-contract-metrics", scope)[:5]])
    put("[실행 주소별 집계](../data/derived/searcher-contract-metrics.csv) · "
        "[집중도와 비교일](../data/derived/searcher-concentration.csv) · "
        "[주소별 관측 역할과 라벨 상태](../data/derived/searcher-labels.csv) · "
        "[FR 관계와 Safe 경로](searcher-builder-relationship.md)\n")
    put("거래·주소·경로는 관측값이고 순위·점유율·위치는 계산값이다. 사업자 귀속은 라벨 대조 전까지 Unknown이다. "
        "실행 주소의 운영 주체, 비공개 주문 경로, 장외 거래는 이 표에서 식별할 수 없다.\n")
    put("**방법 기록** · Fable의 방법론 초안(커밋 `9bfd634` §3–4)에 맞춰 예비 표의 HHI 단위와 정규화 위치를 통일했다. "
        "라벨 검증 전 주소 단위 예비 집계다. 공용 주소 조정, 사업자 단위 비교와 집중도 범위는 미확정이다.\n")
    put(REPRO)
    return "\n".join(doc)


def safe_section(doc, paths, coverage):
    put = doc.append
    put("## 지정 Safe 주소 수취액 재검증\n")
    put(f"[브리프](../docs/g3-extension-brief.md)의 주소 `{SAFE}`를 최종 수취 주소로 조회했다. "
        "Safe 명칭은 브리프에서 가져왔다. 운영자, 수취 목적과 환급 여부는 미확정이다. "
        "같은 해시 안에서 FR 발신, 성공한 상위 경로, 경유 주소 연결과 금액 상한을 대조했다. "
        "중간 이체를 더하지 않고 최종 도착분을 경로별로 한 번만 센다. 제안자 지급 거래는 분리했다.\n")
    old = [r for r in coverage if r["date_utc"] == "2025-10-10"]
    missing = [r["block_number"] for r in old if not r["el_covered"]]
    current = [r for r in coverage if r["date_utc"] == "2026-12-04"]
    data = []
    for name, group in [("2025 보관분", [r for r in old if r["el_covered"]]),
                        *[("2026 " + c, [r for r in current if r["block_class"] == c]) for c in ("C1", "C3", "C4")],
                        ("2026 전체", current)]:
        value = sum(r["received_wei"] for r in group)
        if name == "2025 보관분":
            prior = value
        if name == "2026 C1":
            c1 = value
            ref = sum(r["ref_wei"] for r in group)
        data.append([name, len(group), sum(bool(r["received_wei"]) for r in group),
                     sum(r["tx_count"] for r in group), sum(r["path_count"] for r in group), eth(value)])
    table(doc, ["표본", "확인 블록", "수취 블록", "거래", "도착 경로", "수취 ETH"], data)
    ratio = F(c1, ref)
    print("Safe", eth(prior), eth(c1), "Ref", eth(ref), pct(ratio), "missing", len(missing))
    def compare(actual, expected):
        return "일치" if round(actual, 2) == Decimal(expected) else "불일치"
    put(f"**2026년** · 사건 집중 구간 C1의 수취액은 예비 887.17 ETH와 {compare(Decimal(c1)/ETH, '887.17')}한다. "
        f"같은 C1의 기타 유출(Ref)은 {eth(ref)} ETH다. Safe 수취액 ÷ Ref는 {pct(ratio)}로 "
        f"예비 92.61%와 {compare(Decimal(number(ratio))*100, '92.61')}한다. "
        "Ref는 FR 총유출에서 확인된 제안자 지급액을 뺀 값이다. C3·C4는 이 비율에서 제외했다. "
        "해당 주소로 들어온 금액과 특정 실행 주소의 입금을 짝짓지 않았다.\n")
    put(f"**2025년** · [선행 표본](../prior-2025-1010/cohort100.csv) 중 실행 원본이 있는 "
        f"{len(old)-len(missing)}/{len(old)}블록의 수취 합계는 예비 203.46 ETH와 "
        f"{compare(Decimal(prior)/ETH, '203.46')}한다. {min(missing)}–{max(missing)}의 {len(missing)}개 블록은 "
        "보관 실행 원본이 없어 [Dune A·B](searcher-dune-results.md)에서 별도로 보완했다. "
        "표는 Xatu 보관 범위만 표시한다. 수취 후보가 있는 블록에서만 제안자 지급을 대조했다. "
        "양수 전달값이 확인되지 않는 블록의 지급 분류는 보류했다. 빈칸은 미관측 또는 미판정이고 0은 조사 범위 내 수취가 없는 경우다.\n")
    methods = {"call": "CALL", "suicide": "SELFDESTRUCT (Xatu `suicide`)"}
    table(doc, ["연도", "FR에서 출발한 경로", "최종 이체 유형", "건수"],
          [[year, "중간 주소 경유" if via else "직접", methods[kind], count]
           for (year, via, kind), count in sorted(Counter(
               (t["date_utc"][:4], bool(t["intermediaries"]), t["trace_kind"]) for t in paths).items())])
    put("[최종 경로와 거래 해시](../data/derived/searcher-safe-paths.csv) · "
        "[블록별 관측 범위](../data/derived/searcher-safe-coverage.csv)\n")


def reports(days, out, txs, paths, coverage):
    doc = ["# Searcher–Builder 관계 · 실행 주소와 수수료 수취 주소\n"]
    put = doc.append
    put("**주소 단위 예비 집계** · [사건일과 비교일](searcher-market-structure.md)의 L1 거래를 "
        "최상위 목적지와 수수료 수취 주소(FR)의 쌍으로 집계했다. 직접 입금은 거래별로 FR이 받은 ETH다. "
        "거래 수에는 입금액이 0인 경우도 포함하고 양수 건수를 병기한다. 블록 수는 각 쌍에서 중복을 제거한다. "
        "주소·공개키는 관측값이고 합계·비율은 계산값이다. 사업자 단위는 Unknown이며 공동 운영이나 독점 계약을 판정하지 않았다.\n")
    put("## 사건 집중 구간의 주소 관계\n")
    rows = []
    for scope in SCOPES:
        edges = focus(out, "searcher-builder-matrix", scope)
        stats, = focus(out, "searcher-concentration", scope)
        sample = [t for t in txs if t["window"] == "event" and -600 <= t["offset_s"] < 600 and t[scope+"_l1"]]
        if (len(sample) != sum(t["l1_tx"] for t in edges) or
                sum(t["deposit_wei"] for t in edges) != stats["deposit_wei"]):
            raise ValueError("matrix totals")
        rows.append([KR[scope], stats["contracts"], stats["fee_recipients"], len(edges),
                     sum(e["positive_tx"] > 0 for e in edges), len(sample), eth(stats["deposit_wei"]),
                     eth(stats["entry_sent_wei"])])
    table(doc, ["정의", "실행 주소", "FR", "주소 쌍", "양수 쌍", "거래", "거래별 입금 ETH", "실행 주소 발신 ETH"], rows)
    put("## 주요 실행 주소의 상대 FR\n")
    put(f"실행 주소는 `{ENTRY}`다. 행 비중은 해당 실행 주소의 전체 L1 입금, 열 비중은 해당 FR의 전체 L1 입금이 분모다. "
        "입금액은 우선순위 수수료를 제외했다. 송신 주소와 블록은 쌍별로 중복될 수 있다.\n")
    table(doc, ["정의", "FR", "거래", "양수", "블록", "송신 주소", "입금 ETH", "Tip ETH", "행 비중", "열 비중", "FR 블록 비중"],
          [[KR[scope], short(e["fee_recipient"]), e["l1_tx"], e["positive_tx"], e["blocks"], e["senders"],
            eth(e["deposit_wei"]), eth(e["tip_wei"]), pct(e["share_of_entry_deposit"]),
            pct(e["share_of_fr_l1_deposit"]), pct(e["fr_block_share"])]
           for scope in SCOPES for e in focus(out, "searcher-builder-matrix", scope) if e["entry_contract"] == ENTRY])
    put("Tip은 입금과 우선순위 수수료의 합이다. 행렬의 `random_all_to_fr`은 각 거래를 독립적으로 블록에 균등 배정할 때 "
        "그 행의 모든 거래가 해당 FR에 포함될 계산상 확률이다. FR 블록 점유율을 행의 거래 수만큼 거듭제곱했다. "
        "실제 제출 확률이나 검정 결과로 사용하지 않는다. C4의 FR 역할은 미확정이며 건수·금액을 별도 열에 남겼다. "
        "[블록의 extra_data](../data/derived/searcher-block-extra.csv)와 공개키는 운영자 귀속에 사용하지 않았다.\n")
    put("## FR별 입금 구조\n")
    put("상위 주소 비중과 HHI는 해당 FR의 L1 거래 입금 기준이다. 전체 대비 비중은 해당 FR에서 관측한 "
        "모든 거래의 직접 입금을 분모로 쓴다. 아래는 넓은 정의의 L1 거래가 있는 FR이다.\n")
    table(doc, ["FR", "블록 전체", "L1 블록", "실행 주소", "L1 건수", "L1 입금 ETH", "전체 대비", "상위 주소 비중", "HHI"],
          [[short(r["fee_recipient"]), r["canonical_blocks"], r["blocks"], r["counterparties"], r["l1_tx"],
            eth(r["deposit_wei"]), pct(r["l1_share_of_fr_deposit"]), pct(r["top1_deposit_share"]), dec(r["hhi_deposit"])]
           for r in sorted(focus(out, "builder-dependency"), key=lambda r: -r["deposit_wei"]) if r["l1_tx"]])
    put("## 전달 공개키 확인 범위\n")
    put("정규 해시의 양수 전달 기록에서 확인한 공개키 수에 따라 구분한다. 여러 공개키가 있는 경우 금액을 복제하거나 "
        "한 키에 배분하지 않았다. 미관측은 전달 기록에서 양수 공개키를 확인하지 못한 경우다.\n")
    rows = []
    for scope in SCOPES:
        edges = focus(out, "searcher-builder-matrix", scope)
        for label, sample in (("전체", edges), ("주요 주소", [e for e in edges if e["entry_contract"] == ENTRY])):
            for kind, name in (("single", "단일"), ("multiple", "복수"), ("none", "미관측")):
                rows.append([KR[scope], label, name, sum(e[kind+"_key_tx"] for e in sample),
                             eth(sum(e[kind+"_key_wei"] for e in sample))])
    table(doc, ["정의", "표본", "공개키", "거래", "입금 ETH"], rows)
    put("[거래·입금·블록 행렬](../data/derived/searcher-builder-matrix.csv) · "
        "[실행 주소별 상대 FR](../data/derived/searcher-builder-relationships.csv) · "
        "[FR별 실행 주소 의존도](../data/derived/builder-dependency.csv)\n")
    if len([r for r in coverage if r["date_utc"] in days]) != 100:
        raise ValueError("Safe sample does not match focus")
    safe_section(doc, paths, coverage)
    put(REPRO)
    return market_report(out), "\n".join(doc)
