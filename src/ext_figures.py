"""G3 extension gallery. Offline inputs, integer accounting before display conversion."""
import argparse
import math
from collections import Counter
from statistics import median

from src.ext_charts import BR, DATES, Panel, auctions, cases, read
from src.ext_econ_report import GALLERY
from src.ext_economics import economics, sensitivity
from src.ext_evidence import REPORT, emit
from src.ext_market import grouped, source
from src.g3_charts import BLUE, GRID, LIGHT, MUTED, NAVY, ORANGE, PALE, PAPER, TEAL, render_charts, timeline_chart
from src.g3_plot_data import timeline
from src.g3_supplement import read_sources
from src.g3_windows import ETH, load_blocks, select, split_days

GREY = "94A9B8"
FR = "fee_recipient"
UA = "unit_address"


def addr(s):
    return s[:6]+"…"+s[-4:] if s else "기타"


def table(name, scope="broad"):
    return [r for r in read(name) if r["period"] == "focus" and r["window"] == "event" and r["definition"] == scope]


def price(event):
    result = timeline_chart(timeline(event, read_sources()["price-series"]))
    for mark in result["marks"]:
        t = mark.get("text", "")
        if t.startswith("기준점"):
            mark["text"] = f"기준점 22:48:49 UTC ±60분   /   1분 단위   /   음영은 ±10분   /   정규 블록 {len(event)}개"
        if t.startswith("주황색 점"):
            mark["text"] = "Binance 현물 · Xatu   /   주황 점은 하락 양 끝 종가   /   분별 합계   /   V는 직접 입금과 우선순위 수수료의 합"
    return result


def searchers(units):
    narrow = {r[UA]: r for r in table("searcher-contract-metrics", "narrow")}
    n = sum(int(r["l1_tx"]) for r in units)
    m = sum(int(r["l1_tx"]) for r in narrow.values())
    c = Panel("02", "상위 실행 주소의 청산 거래 입금 점유율",
              f"넓은 L1 입금 상위 10개 주소   ·   넓은 L1 {n}건, 좁은 L1 {m}건   ·   각 정의의 FR 직접 입금 합계 대비", 834)
    c.key(44, 170, TEAL, "넓은 L1")
    c.key(170, 170, BLUE, "좁은 L1")
    c.text(956, 170, "오른쪽 숫자  ·  입금 점유율 (%)", 14, MUTED, "right")
    for t in range(0, 101, 20):
        x = 205+6.6*t
        c.text(x, 210, f"{t}%", 13, MUTED, "center")
        c.line([x, 220, x, 752], GRID)
    for i, r in enumerate(units[:10]):
        y = 227+i*53
        c.text(44, y+21, addr(r[UA]), 16, bold=i == 0)
        for j, (row, color) in enumerate([(r, TEAL), (narrow.get(r[UA]), BLUE)]):
            v = float(row["deposit_share"])*100 if row else None
            if v is not None:
                c.rect(205, y+j*18, 6.6*v, 13, color)
            c.text(956, y+12+j*18, f"{v:.2f}" if row else "—", 14, color, "right", True)
    return c.finish("— 해당 정의의 거래 미관측    ·    주소별 합산이며 사업자 귀속은 미확정")


def matrix_data(edges, units, limit, metric):
    chosen = [r[UA] for r in units[:limit]]
    total, cells = Counter(), Counter()
    for e in edges:
        v = int(e[metric])
        total[e[FR]] += v
        cells[e[UA] if e[UA] in chosen else "", e[FR]] += v
    if sum(cells.values()) != sum(int(u[metric]) for u in units):
        raise ValueError("address totals differ")
    return chosen+[""], [k for k, v in total.most_common() if v], cells, total


def flows(edges, units):
    left, right, cells, totals = matrix_data(edges, units, 5, "deposit_wei")
    total = sum(totals.values())
    positive = sum(int(r["positive_tx"]) for r in units)
    c = Panel("03", "청산 실행 주소에서 수수료 수취 주소로",
              f"넓은 L1    ·    실행 주소 {len(units)}개    ·    양의 입금 {positive}건    ·    직접 입금 {total/ETH:,.3f} ETH    ·    띠 두께는 입금액에 비례", 895)
    c.text(44, 175, "실행 주소    /    입금액 상위 5개와 나머지", 16, bold=True)
    c.text(956, 175, "수수료 수취 주소 (FR)", 16, align="right", bold=True)
    height, gap = 385, 46
    start = 206
    scale = height/total
    palette = {fr: ink for fr, ink in zip(right, (TEAL, BLUE))}
    targets = {}
    y = start+(len(left)-len(right))*gap/2
    for fr in right:
        h = totals[fr]*scale
        targets[fr] = y
        c.rect(773, y, 12, h, palette[fr])
        c.text(804, y+h/2-3, addr(fr), 17, palette[fr], bold=True)
        c.text(804, y+h/2+20, f"{totals[fr]/ETH:,.3f} ETH", 15, MUTED)
        y += h+gap
    y = start
    for u in left:
        amount = sum(cells[u, fr] for fr in right)
        h = amount*scale
        c.rect(214, y, 12, h, NAVY)
        c.text(197, y+h/2-3, addr(u) if u else f"나머지 {len(units)-5}개", 16, NAVY, "right", True)
        c.text(197, y+h/2+18, f"{amount/ETH:,.3f} ETH", 14, MUTED, "right")
        for fr in right:
            thick = cells[u, fr]*scale
            if not thick:
                continue
            coords = []
            for offset, steps in [(0, range(51)), (thick, range(50, -1, -1))]:
                for j in steps:
                    t = j/50
                    coords.extend([226+(773-226)*t, y+(targets[fr]-y)*t*t*(3-2*t)+offset])
            c.mark("area", coords, palette[fr], opacity=.60)
            targets[fr] += thick
            y += thick
        y += gap
    return c.finish(f"입금 합계가 0인 FR {len(totals)-len(right)}개는 생략    ·    최상위 목적지별 합계로 지급자나 계약 관계는 미확정")


def matrix(edges, units):
    left, right, cells, total = matrix_data(edges, units, 10, "l1_tx")
    c = Panel("04", "청산 거래의 실행 주소와 블록 수수료 수취 주소",
              f"넓은 L1 {sum(total.values())}건    ·    입금액 상위 10개 실행 주소와 나머지    ·    입금액이 0인 거래 포함", 840)
    c.text(44, 172, "진한 색일수록 거래 수가 많음   ·   색 농도는 로그 변환   ·   숫자는 거래 수 (건)", 15, MUTED)
    w = 752/len(right)
    c.text(44, 217, "실행 주소   /   FR", 15, bold=True)
    for j, fr in enumerate(right):
        c.text(204+w*(j+.5), 217, addr(fr), 14, NAVY, "center", True)
    for i, u in enumerate(left):
        y = 230+47*i
        c.text(44, y+27, addr(u) if u else f"나머지 {len(units)-10}개", 15)
        for j, fr in enumerate(right):
            v = cells[u, fr]
            t = math.log1p(v)/math.log1p(max(cells.values()))
            col = "".join(f"{round(a*(1-t)+b*t):02X}" for a,b in zip((230,244,241),(0,97,98)))
            x = 204+w*j
            c.rect(x+2, y, w-4, 43, col if v else "F4F7F9")
            c.text(x+w/2, y+27, str(v) if v else "—", 16, PAPER if t>.60 else NAVY if v else GREY, "center", True)
    return c.finish("— 해당 조합 미관측    ·    거래 포함 사실로 독점 여부나 주문 경로를 판단할 수 없음")


def position():
    tx = select([r for r in source("searcher-l1-txs") if r["window"] == "event"], "focus")
    bins = [Counter(), Counter()]
    for r in tx:
        n = r["block_tx_count"]-1
        if not 0 <= r["tx_index"] <= n or n == 0:
            raise ValueError("unresolved normalized position")
        for j, field in enumerate(("broad_l1", "narrow_l1")):
            if r[field]:
                bins[j][min(9, 10*r["tx_index"]//n)] += 1
    c = Panel("11", "청산 실행 거래가 포함된 블록 내 위치",
              "첫 거래 0%에서 마지막 거래 100%까지    ·    블록 내 인덱스 ÷ (거래 수 − 1)    ·    구간별 거래 수", 650)
    ceiling = math.ceil(max(max(b.values()) for b in bins)/20)*20
    for k in range(5):
        y = 505-73*k
        c.line([86,y,950,y], GRID)
        c.text(74, y+5, str(ceiling*k//4), 13, MUTED, "right")
    for j, (name, ink) in enumerate([("넓은", TEAL), ("좁은", BLUE)]):
        c.key(44+j*196, 171, ink, f"{name} L1  ·  {sum(bins[j].values())}건")
        for i in range(10):
            x, v = 129+86.4*i, bins[j][i]
            h = 292*v/ceiling
            c.rect(x-28+30*j, 505-h, 26, h, ink)
            c.text(x-15+30*j, 497-h, str(v), 14, ink, "center", True)
            if not j:
                c.text(x, 533, f"{i*10}–{i*10+10}", 14, MUTED, "center")
    c.text(518, 569, "블록 내 상대 위치 (%)", 15, MUTED, "center")
    return c.finish("각 구간은 왼쪽 끝을 포함하며 마지막은 100%도 포함    ·    실제 전송 순서 미관측")

def values(focus):
    by_fr = sorted(grouped(focus, FR).items(), key=lambda pair: -len(pair[1]))
    c = Panel("05", "수수료 수취 주소별 블록 가치 분포",
              f"정규 블록 {len(focus)}개   ·   FR {len(by_fr)}개   ·   한 점은 한 블록   ·   V = 직접 입금 + 우선순위 수수료", 774)
    colors = {"C1": TEAL, "C3": BLUE, "C4": ORANGE}
    for j, (label, col) in enumerate(colors.items()):
        c.key(44+96*j, 171, col, label)
    c.key(340, 171, NAVY, "FR별 중앙값")
    c.text(956, 171, "블록 가치 V  ·  ETH  /  로그 축", 14, MUTED, "right")
    px = lambda v: 266+665*(3+math.log10(v))/6
    for i in range(-3, 4):
        x = px(10**i)
        c.line([x, 207, x, 674], GRID)
        c.text(x, 698, f"{10**i:g}", 14, MUTED, "center")
    for i, (fr, group) in enumerate(by_fr):
        y = 234+i*52
        c.text(44, y+5, addr(fr), 16, bold=True)
        c.text(222, y+5, f"{len(group)}개", 14, MUTED, "right")
        c.line([266, y, 931, y], GRID)
        for j, r in enumerate(group):
            dy = ((j*7 % 13)-6)*2 if len(group)>1 else 0
            c.dot(px(r["v_wei"]/ETH), y+dy, colors[r["block_class"]], 4.7, .75)
        x = px(median(r["v_wei"]/ETH for r in group))
        c.line([x, y-17, x, y+17], NAVY, 2)
    return c.finish("C1만 제안자 지급 확정    ·    C4의 FR 역할과 주소별 사업자 귀속은 미확정")


def payout(focus):
    sample = [r for r in focus if r["block_class"] == "C1"]
    groups = [("", sample)]+sorted(grouped(sample, FR).items(), key=lambda kv: -len(kv[1]))
    c = Panel("07", "수수료 수취 주소별 제안자 지급 비율",
              f"C1 {len(sample)}개 블록   ·   제안자 지급 합계 ÷ 분모 합계   ·   V에서 뺀 유출 범위에 따른 민감도", 748)
    methods = [("gross", "차감 없음", NAVY), ("adjusted", "R1 차감", TEAL),
               ("r1_r2_r3", "R1 + R2 + Safe 차감", ORANGE), ("net", "전체 Ref 차감", BLUE)]
    for j, (_, label, col) in enumerate(methods):
        c.key([44, 208, 357, 620][j], 171, col, label)
    for tick in range(0, 101, 20):
        x = 239+6.14*tick
        c.text(x, 212, f"{tick}%", 14, MUTED, "center")
        c.line([x, 225, x, 641], GRID)
    for i, (fr, rows) in enumerate(groups):
        y = 240+i*143
        c.text(44, y+43, addr(fr) if fr else "C1 전체", 18, bold=True)
        c.text(44, y+66, f"{len(rows)}개 블록", 15, MUTED)
        for j, (method, _, col) in enumerate(methods):
            v = 100*float(sensitivity(rows, method)["ratio"])
            if not 0 <= v <= 100:
                raise ValueError("payout outside chart axis")
            c.rect(239, y+28*j, v*6.14, 20, col)
            c.text(956, y+28*j+16, f"{v:.3f}%", 16, col, "right", True)
    c.text(44, 669, "R1  같은 블록 지급자 측 도착    /    R2  공개 환급 주소 도착    /    Safe  지정 주소 도착    /    Ref  Pay 외 FR 유출", 14, MUTED)
    return c.finish("지정 Safe의 수취 목적과 블록별 순이익은 미확정    ·    주소 간 표본 크기에 차이가 있음")


def concentration(focus):
    rows = [r for r in focus if r["u2_hhi"] is not None]
    popular = Counter(r[FR] for r in rows).most_common(2)
    palette = {popular[0][0]: TEAL, popular[1][0]: ORANGE, "": BLUE}
    c = Panel("08", "블록 내 직접 입금 집중도와 블록 가치",
              f"양의 직접 입금이 있는 블록 {len(rows)}개 / {len(focus)}개   ·   U2 실행 주소별 입금액 비중의 제곱합 × 10,000", 742)
    for i,(fr,color) in enumerate(palette.items()):
        c.key(44+216*i, 172, color, "FR   "+addr(fr))
    c.text(956, 172, "세로  V (ETH)  ·  로그 축", 14, MUTED, "right")
    px = lambda v: 113+v*.0817
    py = lambda v: 598-(math.log10(v)+3)*64
    for i in range(-3, 4):
        y = py(10**i)
        c.line([113, y, 930, y], GRID)
        c.text(99, y+5, f"{10**i:g}", 14, MUTED, "right")
    for i in range(0, 10001, 2000):
        c.line([px(i), 214, px(i), 598], GRID)
        c.text(px(i), 622, f"{i:,}", 14, MUTED, "center")
    for r in rows:
        c.dot(px(float(r["u2_hhi"])), py(r["v_wei"]/ETH), palette.get(r[FR], BLUE), 5, .72)
    c.text(520, 660, "직접 입금액 집중도 (HHI)", 16, MUTED, "center")
    return c.finish("한 점은 한 블록    ·    탐색용 비교    ·    사업자 단위 집중도와 인과관계는 미확정")


def comparison(days):
    c = Panel("09", "사건일과 비교일의 관측 입찰 경쟁",
              f"{BR}    ·    일별 블록 중앙값    ·    괄호 안은 유효 블록 수    ·    패널별 가로축 범위가 다름", 814, DATES)
    c.key(44, 168, TEAL, "사건일")
    c.key(165, 168, GREY, "주별 비교일")
    c.text(956, 168, "입찰창  ·  기준 시점 직전 2초", 14, MUTED, "right")
    for j, (mode, origin) in enumerate([("br_adopted_", "정규 해시 기록 기준"), ("br_start_", "슬롯 시작 기준")]):
        y = 213+278*j
        c.text(44, y, origin, 17, bold=True)
        for i, (key, title) in enumerate([("n_pk","공개키 수 (개)"),("gap","상위 입찰 격차 (%)"),
                                          ("lc_max","누적 선두 교체 (회)"),("lc_latest","최신 선두 교체 (회)")]):
            x = 125+211*i
            c.text(x, y+36, title, 15, MUTED, bold=True)
            pairs = []
            for k, (date, group) in enumerate(days.items()):
                v = [float(r[mode+key]) for r in select(group,"focus") if r[mode+key] is not None]
                pairs.append((date, median(v)*(100 if key=="gap" else 1), len(v)))
            top = max(v for _,v,_ in pairs)
            for k, (date, v, n) in enumerate(pairs):
                yy = y+58+k*34
                if not i:
                    c.text(44, yy+13, date[5:].replace("-", "."), 15, TEAL if not k else MUTED, bold=not k)
                c.rect(x, yy, 99*v/top if top else 0, 16, GREY if k else TEAL)
                fmt = f"{v:.3f}" if key=="gap" else f"{v:g}"
                c.text(x+193, yy+14, f"{fmt}  ({n})", 14, NAVY, "right", not k)
        if not j:
            c.line([44, y+244, 956, y+244], GRID)
    return c.finish("일부 릴레이 관측    ·    채택 기준 표본은 정규 해시 기록에 조건화    ·    미관측은 제외", "Xatu  ·  릴레이별 입찰")


def allocation(blocks, selected):
    items = [r for r in selected if r["representative"] == "1"]
    by_number = {r["block_number"]:r for r in blocks}
    c = Panel("10", "대표 블록의 가치 분배와 회계 차액",
              f"C1 대표 사례 {len(items)}개    ·    V 대비 비중    ·    음의 차액은 0 왼쪽에 따로 표시    ·    아래 수치는 ETH", 807, DATES)
    for x, col, label in [(44, TEAL, "제안자 지급"), (220, ORANGE, "지정 Safe"), (396, BLUE, "나머지 Ref"), (580, GREY, "차액  V − Pay − Ref")]:
        c.key(x, 171, col, label)
    zero, scale = 251, 6.3
    for t in (0, 25, 50, 75, 100, 110):
        x = zero+t*scale
        c.line([x, 228, x, 711], GRID if t else NAVY)
        c.text(x, 213, f"{t}%", 14, MUTED, "center")
    for i, s in enumerate(items):
        n = int(s["block_number"])
        r = by_number[n]
        y = 242+i*96
        c.text(44, y+21, str(n), 17, bold=True)
        c.text(44, y+51, "  ·  ".join(filter(None,[s["rule_cases"],"사후" if s["posthoc"]=="1" else ""])), 14, MUTED)
        v, pay, safe, ref, rest = [r[k+"_wei"] for k in ("v","pay","r3","ref","after_pay_ref")]
        x = zero
        for amount, col in [(pay, TEAL), (safe, ORANGE), (ref-safe, BLUE), (rest, GREY)]:
            w = amount/v*100*scale
            c.rect(x if w>=0 else zero+w, y, abs(w), 30, col)
            x += w
        c.rect(243, y+39, 711, 23, PAPER)
        c.text(251, y+56, f"V  {v/ETH:,.4f}      지급  {pay/ETH:,.4f}      Safe  {safe/ETH:,.4f}      "
               f"기타 유출  {(ref-safe)/ETH:,.4f}      차액  {rest/ETH:+,.4f}", 14, MUTED)
    return c.finish("G4는 비교일    ·    사후 선정 사례 포함    ·    차액은 순이익으로 해석할 수 없음")


def build():
    days = split_days(load_blocks())
    units = sorted(table("searcher-contract-metrics"), key=lambda r:-int(r["deposit_wei"]))
    edges = table("searcher-builder-matrix")
    blocks = economics()
    focus = select(next(iter(split_days(blocks).values())), "focus")
    selected = cases()
    charts = auctions(selected)
    plots = [price(next(iter(days.values()))), searchers(units), flows(edges,units), matrix(edges,units), values(focus),
             charts["ext-06-auctions"], payout(focus), concentration(focus), comparison(days), allocation(blocks,selected), position()]
    if len(plots) != len(GALLERY):
        raise ValueError("incomplete gallery")
    charts.update({"ext-"+key: plot for (key,_),plot in zip(GALLERY,plots)})
    return charts


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true")
    images = render_charts(build())
    emit({REPORT/"figures"/(key+".png"): body for key,body in images.items()}, parser.parse_args().verify)
