"""Produce the G3 numerical report from the same records exported to the CSVs."""
from collections import defaultdict
from decimal import Decimal

from src.g3_plot_data import anchor
from src.g3_windows import ETH, FROZEN, SHIFTS, number

PERIODS = {"focus": "집중 ±10분", "decline": "하락 10분", "after": "이후 10분", "full": "전체 ±60분"}
SIZES = {"blocks": "정규 블록 수", "C1": "C1 블록 수", "C2": "C2 블록 수",
         "C3": "C3 블록 수", "C4": "C4 블록 수", "c1_negative_net": "순수취 음수 C1"}
L1 = {"broad_l1_tx": "넓은 L1 거래 수", "narrow_l1_tx": "좁은 L1 거래 수",
      "broad_l1_dep_share": "넓은 L1 입금 비중", "narrow_l1_dep_share": "좁은 L1 입금 비중"}
VALUE = {"dep_eth": "직접 입금 합계", "broad_l1_dep_eth": "넓은 L1 입금액", "narrow_l1_dep_eth": "좁은 L1 입금액",
         "v_sum_eth": "V 합계", "v_median_eth": "V 중앙값"}
PAYOUT = {"gross_ratio": "총수취 합산 비율", "gross_median": "총수취 비율 중앙값",
          "net_ratio": "순수취 합산 비율", "net_median": "순수취 비율 중앙값"}
COMP_LABELS = {"n_pk": "공개키 수", "gap": "상위 두 키 격차",
               "lc_max": "선두 교체 · 최고가", "lc_latest": "선두 교체 · 최신가"}
BR = {}
for when, mode in (("adopted", "채택"), ("start", "시작")):
    for metric, label in COMP_LABELS.items():
        for stat, name in (("obs", "표본 수"), ("median", "중앙값"), ("mean", "평균")):
            BR[f"br_{when}_{metric}_{stat}"] = f"{mode} · {label} {name}"
LABELS = {**SIZES, **L1, **VALUE, **PAYOUT, **BR}
PCT = {k for k in LABELS if k.endswith("_share") or k in PAYOUT or
       ("_gap_" in k and not k.endswith("_obs"))}


def fmt(key, value):
    if value is None:
        return "결측"
    x = Decimal(number(value, 26))
    if key in PCT:
        return f"{x * 100:,.4f}%"
    if key.endswith("_eth"):
        return f"{x:,.9f}" if 0 < abs(x) < Decimal("0.000001") else f"{x:,.6f}"
    return f"{x:,.3f}".rstrip("0").rstrip(".")


def table(output, header, data):
    output.extend(["| " + " | ".join(header) + " |", "|---|" + "---:|" * (len(header)-1)])
    for row in data:
        if len(row) != len(header):
            raise ValueError("report column mismatch")
        output.append("| " + " | ".join(map(str, row)) + " |")
    output.append("")


def price_table(sections, dates, prices):
    sections.append("## ETHUSDT 분별 종가\n")
    sections.append("Binance 현물 1초봉을 매일 기준점에 맞춰 [−60분, +60분)에서 60초씩 묶었다. "
                    "각 구간 끝 1µs 전의 종가를 사용했다. 최저·최고는 구간 안의 1초 종가 기준이다. "
                    "단위는 USDT다. [사건·비교일 전체 시계열](../data/derived/price-series.csv)\n")
    data = []
    for day in dates:
        sample = [r for r in prices if r["date_utc"] == day]
        closes = {r["stop_s"]: r["ethusdt_close"] for r in sample}
        data.append([day, sum(r["seconds"] for r in sample), len(sample),
                     *(f"{closes[s]:,.2f}" for s in (-600, 0, 600, 3600))])
    table(sections, ["날짜 UTC", "1초봉 수", "분별 종가 수", "−10분", "기준점", "+10분", "+60분"], data)


def protocol_tables(sections, protocols, transactions):
    put = sections.append
    put("### 사건 집중 구간의 L1 거래별 프로토콜과 직접 입금\n")
    put("각 정의에 속하는 L1 이벤트만 사용하고 같은 거래의 동일 프로토콜은 한 번만 센다. "
        "한 거래에 여러 프로토콜이 남으면 입금 전액을 복수 프로토콜 행에 한 번만 넣었다. 프로토콜별 배분액은 미확정이다. "
        "L2만 있는 거래는 제외했다. "
        "거래 수에는 입금 0인 거래도 포함한다. 비중의 분모는 같은 정의의 L1 직접 입금 합계다.\n")
    put("**복수 포함액**은 해당 프로토콜의 L1 이벤트가 있는 모든 거래의 입금 합계다. "
        "복수 프로토콜 거래가 각 행에 중복되므로 이 열은 합산하지 않는다. "
        "[거래별 이벤트](../data/derived/focus-l1-txs.csv) · [사건·비교일 집계](../data/derived/focus-protocols.csv)\n")
    for scope, title in (("broad", "넓은 정의"), ("narrow", "좁은 정의 · Aave V3 Core와 Comet USDC·USDT")):
        put(f"#### {title}\n")
        sample = [p for p in protocols if p["window"] == "event" and p["definition"] == scope]
        data = []
        for p in sample:
            name = p["protocol"]
            if scope == "narrow" and name not in ("Aave V3", "Compound", "multi"):
                continue
            inclusive = "—" if name == "multi" else fmt("dep_eth", Decimal(p["inclusive_wei"]) / ETH)
            data.append(["복수 프로토콜" if name == "multi" else name, p["l1_tx"], p["positive_tx"],
                         fmt("dep_eth", p["deposit_eth"]), fmt("broad_l1_dep_share", p["share_of_l1"]), inclusive])
        total = sum(p["deposit_wei"] for p in sample)
        share = sum(p["share_of_l1"] for p in sample) if total else None
        data.append(["**합계**", sum(p["l1_tx"] for p in sample), sum(p["positive_tx"] for p in sample),
                     fmt("dep_eth", Decimal(total) / ETH), fmt("broad_l1_dep_share", share), "—"])
        table(sections, ["L1 프로토콜", "거래 수", "양수 입금 거래 수", "직접 입금 (ETH)", "비중", "복수 포함액 (ETH)"], data)
    put("#### 복수 프로토콜 행의 세부 내역\n")
    data = []
    for scope, label in (("broad", "넓은"), ("narrow", "좁은")):
        groups = defaultdict(list)
        for r in transactions:
            names = r[scope+"_l1_protocols"]
            if r["window"] == "event" and "|" in names:
                groups[names].append(r["deposit_wei"])
        for names, values in sorted(groups.items(), key=lambda item: -sum(item[1])):
            data.append([label, names.replace("|", " + "), len(values), fmt("dep_eth", Decimal(sum(values)) / ETH)])
    table(sections, ["정의", "같은 거래의 L1 프로토콜", "거래 수", "직접 입금 (ETH)"], data)


def transaction_tables(sections, pair, transactions):
    sections.append("### 블록별 직접 입금 상위 10건\n")
    sections.append("성공한 최상위·내부 ETH 입금을 거래 해시별로 합산했다. 입금액 내림차순이며 동액이면 해시 오름차순이다. "
                    "비중과 누적 비중의 분모는 해당 블록의 직접 입금 합계다. 넓은·좁은 L1은 청산 실행 여부다. "
                    "L2는 담보 매입이며 —는 해당 이벤트가 없다는 뜻이다. "
                    "[전체 거래 해시·금액·태그·순위](../data/derived/anatomy-txs.csv)\n")
    for role, block in zip("AB", pair):
        group = [r for r in transactions if r["role"] == role]
        sections.append(f"#### {role} · 블록 {block['block_number']} · 입금 거래 {len(group)}건\n")
        data = []
        for r in group:
            if not r["top_10"]:
                continue
            tx = r["tx_hash"]
            names = [f"{layer.upper()} " + r["broad_"+layer+"_protocols"].replace("|", " + ")
                     for layer in ("l1", "l2") if r["broad_"+layer]]
            data.append([r["rank"], f"`{tx[:10]}…{tx[-6:]}`", fmt("dep_eth", r["deposit_eth"]),
                         fmt("gross_ratio", r["share"]), fmt("gross_ratio", r["cumulative_share"]),
                         "예" if r["broad_l1"] else "아니요", "예" if r["narrow_l1"] else "아니요",
                         ", ".join(names) or "—"])
        table(sections, ["순위", "거래 해시 (축약)", "직접 입금 (ETH)", "비중", "누적 비중", "넓은 L1", "좁은 L1",
                         "이벤트·프로토콜"], data)


def report(days, contrasts, pair, audit, ranks, tables, sources, protocols):
    event = next(iter(days.values()))
    zero = anchor(event)
    dates = list(days)
    index = {(r["period"], r["shift_s"], r["metric"]): r for r in contrasts}
    sections = []
    put = sections.append
    put("# G3 구간 비교와 해부 블록\n")
    put(f"사건 기준점은 **{zero:%Y-%m-%d %H:%M:%S} UTC**다. 비교일은 {', '.join(dates[1:])}의 같은 UTC 시각이다. "
        "슬롯 시작 시각으로 배정하며 시작은 포함하고 끝은 제외한다. 하락 구간은 기준점 직전 10분, 이후 구간은 직후 10분이다.\n")
    put("**입력 QA** · [블록 표](../data/derived/block-metrics.csv)와 [수집 원장](../data/provenance.md)에 기록된 "
        "기존 Binance ZIP 및 Xatu 실행 계층 원본을 사용했다. 종가·해시·이체·이벤트·전달·입찰 기록은 관측값이다. "
        "프로토콜 태그는 [동결 허용 목록](../data/liquidation-allowlist.json)의 주소와 topic0으로 판정했다. "
        "구간 통계·거래별 합계·순위상관은 계산값이다. 추정·보간·원본 재수집은 없다.\n")
    put(f"블록 표 SHA-256은 `{FROZEN}`이다. "
        "[동결 기준](../docs/g1-event-freeze.md), [지표 정의](../docs/decisions.md), "
        "[1단계 검증](g3-block-metrics.md)을 적용했다.\n")
    price_table(sections, dates, sources["price-series"])
    put("## 사건과 비교 4주\n")
    put("각 칸은 **사건 / 비교 주별 산술평균 [최솟값–최댓값]** 순서다. "
        "비교일마다 먼저 같은 구간의 지표를 계산한 뒤 네 주에 같은 가중치를 줬다. "
        "금액 단위는 ETH다. [주별 원표](../data/derived/window-metrics.csv)에는 전후 각 60분도 별도 수록했다.\n")

    def comparison(metric, period):
        r = index[period, 0, metric]
        e, m, lo, hi = [fmt(metric, r[name]) for name in ("event", "control_mean", "control_min", "control_max")]
        return f"{e} / {m} [{lo}–{hi}]"

    def panel(keys):
        table(sections, ["지표", *PERIODS.values()],
              [[LABELS[k], *(comparison(k, p) for p in PERIODS)] for k in keys])

    put("### 블록·청산·가치\n")
    put("L1은 청산 실행 이벤트가 하나 이상 있는 거래다. L1 입금 비중은 해당 거래의 직접 입금 합계 ÷ 전 정규 블록의 직접 입금 합계다. "
        "좁은 정의는 Aave V3 Core와 Comet USDC·USDT, 넓은 정의는 동결 허용 목록의 L1 전체다. "
        "블록 가치 V는 직접 입금과 우선순위 수수료의 합이다.\n")
    panel([*SIZES, *L1, *VALUE])
    protocol_tables(sections, protocols, sources["focus-l1-txs"])
    put("### C1 지급 비율\n")
    put("총수취는 V, 순수취는 V − Ref다. 합산은 ΣPay ÷ Σ수취액, 중앙값은 개별 블록 Pay ÷ 수취액의 중앙값이다. "
        "C1만 포함했고 음수 순수취의 부호와 100% 초과값을 유지했다.\n")
    panel(PAYOUT)
    put("### BloXroute Regulated 관측 표본\n")
    put("해당 릴레이에서 정규 부모 해시가 일치하는 입찰만 사용했다. 채택은 정규 해시 입찰의 기록 시각, 시작은 슬롯 시작 시각이다. "
        "상위 두 공개키 격차는 키별 최고가로 계산한 (1위 − 2위) ÷ 1위다. 선두 교체는 평가 직전 2초 동안의 공개키별 최고가 유지·최신가 갱신 기준이다. "
        "블록별 관측값의 중앙값과 평균을 병기한다. 공개키와 두 선두 교체 지표의 표본 수가 같다. 기록이 없는 경우는 제외하고 관측된 0은 유지했다.\n")
    for mode, title in (("adopted", "채택 시각"), ("start", "슬롯 시작")):
        put(f"#### {title}\n")
        panel([k for k in BR if k.startswith("br_" + mode) and not ("_lc_" in k and k.endswith("_obs"))])

    put("## 기준점 이동 민감도\n")
    put("사건과 비교일의 중심을 똑같이 이동했다. 표의 수치는 **사건 − 비교 4주 평균**이다. "
        "비율과 격차의 단위는 %p, 금액 단위는 ETH다. 원래 차이와 이동 후 차이의 부호가 반대이면 **↔**로 표시했다. "
        "`reversed`는 양수와 음수 사이의 반전만, `sign_changed`는 0과의 변화도 포함한다. 판정은 반올림 전 값으로 했다. "
        "[민감도 전체 표](../data/derived/window-comparison.csv)에는 사건값·비교 평균·범위·차이·부호·반전 여부가 있다. "
        "±60분 이동창은 입력 범위 밖으로 나가므로 자르거나 결측분을 채우지 않았다.\n")
    for period in ("focus", "decline", "after"):
        flipped = [key for key in LABELS if any(index[period, s, key]["reversed"] for s in SHIFTS)]
        keys = list(dict.fromkeys([*L1, "v_sum_eth", "v_median_eth", *PAYOUT,
                                   *(k for k in BR if k.endswith("_median")), *flipped]))
        put(f"### {PERIODS[period]} · 반전 지표 {len(flipped)}개\n")
        put("반전 지표는 " + ", ".join(LABELS[k] for k in flipped) + "이다.\n")
        data = []
        for key in keys:
            cells = []
            for shift in SHIFTS:
                r = index[period, shift, key]
                v = Decimal(number(r["difference"], 28)) * (100 if key in PCT else 1)
                cell = f"{v:+,.5f}" if v else "0"
                cells.append(f"**{cell} ↔**" if r["reversed"] else cell)
            data.append([LABELS[key], *cells])
        table(sections, ["지표", "−5분", "−1분", "기준", "+1분", "+5분"], data)

    put("## Q5 해부 쌍\n")
    a = pair[0]
    same = [r for r in audit[1:] if r["l1_distance"] == audit[1]["l1_distance"]]
    chosen = (f"블록 번호 거리로 {pair[1]['block_number']}를 B로 선정했다." if len(pair) == 2 else
              "허용 차이 이내의 후보가 없어 A만 선정했다.")
    put(f"집중 구간 C1 {len(audit)}개 중 정규 해시의 양수 전달값이 가장 큰 블록 {a['block_number']}을 A로 선정했다. "
        f"A를 뺀 {len(audit)-1}개에서 넓은 L1 건수 차이의 최솟값은 {audit[1]['l1_distance']}건이며 동률 후보는 {len(same)}개다. "
        f"허용 차이는 max(2, A 건수 × 10%) = {audit[0]['max_l1_distance']}건이다. "
        f"{chosen} [전체 후보 순서](../data/derived/q5-candidates.csv)\n")
    table(sections, ["구분", "블록", "넓은 L1", "좁은 L1", "건수 차이", "블록 번호 거리", "전달값 (ETH)"],
          [["동률 후보" if r["role"] == "candidate" else r["role"], r["block_number"], r["broad_l1_tx"], r["narrow_l1_tx"], r["l1_distance"],
            r["block_distance"], f"{Decimal(r['delivered_wei']) / ETH:.18f}"] for r in [audit[0], *same]])
    put("### 직접 입금 대조\n")
    table(sections, ["블록", "슬롯 시작 UTC", "입금 거래 수", "송신 주소 수", "최대 송신 주소 비중",
                     "입금 합계 (ETH)", "총수취 지급 비율"],
          [[r["block_number"], r["slot_start_utc"][11:19], r["dep_tx_count"], r["dep_sources"],
            fmt("gross_ratio", r["dep_largest_source_share"]), f"{Decimal(r['dep_wei']) / ETH:.18f}",
            fmt("gross_ratio", r["payout_ratio"])] for r in pair])
    categories = {"l1": "L1", "l2_only": "L2만", "neither": "L1·L2 없음"}
    table(sections, ["블록", "정의", "거래 태그", "입금 거래 수", "직접 입금 (ETH)", "블록 직접 입금 비중"],
          [[r["role"], "넓은" if r["definition"] == "broad" else "좁은", categories[r["category"]],
            r["deposit_tx_count"], number(r["deposit_eth"]), fmt("gross_ratio", r["share"])]
           for r in tables["figure-2-deposits"]])
    put("L1과 L2가 함께 있는 거래는 L1에만 넣었다. 각 정의에서 세 범주 합계와 블록 입금 합계의 차이는 0 wei다. "
        "최대 송신 주소 비중의 집계 단위는 주소다. 아래 표는 좁은 L1과 그 외 넓은 L1을 거래 단위로 구분한다.\n")
    table(sections, ["블록", "좁은 L1 건수", "좁은 L1 입금 (ETH)", "넓은 L1 중 좁은 L1 제외 건수", "해당 입금 (ETH)"],
          [[r["block_number"], r["narrow_l1_tx"], f"{Decimal(r['narrow_l1_dep_wei']) / ETH:.18f}",
            r["broad_l1_tx"] - r["narrow_l1_tx"],
            f"{Decimal(r['broad_l1_dep_wei'] - r['narrow_l1_dep_wei']) / ETH:.18f}"] for r in pair])
    transaction_tables(sections, pair, sources["anatomy-txs"])
    put("## 순위상관\n")
    put("사건 집중 구간에서 정의별로 L1 양수 C1이 30개 이상인 경우에만 계산했다. "
        "계산 표본은 L1이 0인 블록을 포함한 집중 구간 C1 전체다. X는 블록별 L1 거래 수, Y는 채택 입찰가 또는 V다. "
        "동률에 평균 순위를 부여하고 두 순위의 피어슨 상관을 계산했다. [계수 표](../data/derived/q5-spearman.csv)\n")
    table(sections, ["X", "Y", "L1 양수 C1", "C1 전체", "Spearman ρ"],
          [["넓은 L1" if r["x"].startswith("broad") else "좁은 L1",
            "채택 입찰가" if r["y"] == "delivered_wei" else "V", r["positive_l1_c1"],
            r["c1_n"], f"{r['rho']:.6f}" if r["rho"] is not None else "미산출"] for r in ranks])
    put("## 그림과 입력 자료\n")
    names = ["1분별 ETHUSDT 종가·청산 거래·블록 가치", "직접 입금 구성과 상위 10개 거래",
             "BloXroute Regulated의 두 평가 시각", "총수취·순수취 지급 비율 분포"]
    for i, (k, title) in enumerate(zip(tables, names), 1):
        put(f"### 그림 {i} · {title}\n")
        put(f"[자료 CSV · {len(tables[k]):,}행](../data/derived/{k}.csv)\n")
        if i == 2:
            put(f"[거래별 자료 · {len(sources['anatomy-txs'])}행](../data/derived/anatomy-txs.csv)\n")
        put(f"![{title}](figures/{k}.png)\n")
    put("그림 1은 사건일의 구간 끝 종가와 구간별 L1 건수·V 합계다. 그림 2는 넓은 정의이며 별표는 좁은 L1에서 제외되는 거래다. "
        "그림 3의 점은 슬롯별 관측값이며 상대 격차는 백분율로 표시했다. "
        "그림 4의 구간 번호 −1은 0% 미만, 0–9는 10%p 단위로 하한 포함·상한 제외, 9의 상한은 100% 포함, 10은 100% 초과다. "
        "비교 빈도는 주별 C1 내 비중의 산술평균이다.\n")
    put("## 재현과 QA\n")
    put("보관 원본과 PyArrow가 있는 환경에서 다음 명령으로 가격과 거래별 CSV를 재생성·검증한다. "
        "ZIP·실행 계층 파일의 SHA-256과 각 날짜의 1초봉 연속성을 확인한다. "
        "집중 구간의 블록별 청산 건수·입금액은 동결 블록 표와 wei 단위로 대조한다.\n")
    put("```sh\nmake g3-supplement\nmake g3-supplement-verify\n```\n")
    put("저장소의 CSV만으로 아래 명령을 실행할 수 있다. 수치 표는 Python 표준 라이브러리, "
        "PNG는 macOS Swift·Core Graphics·Core Text를 사용한다. 검증은 표·보고서·PNG를 바이트 단위로 대조한다. "
        "모든 명령은 오프라인으로 실행한다. CSV의 입금액은 ETH 또는 wei, 가격은 USDT, 비율은 1이 100%인 소수다.\n")
    put("```sh\nmake g3-results\nmake g3-results-verify\nmake check\n```")
    return "\n".join(sections) + "\n"
