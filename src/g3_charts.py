"""Static publication charts. Use the macOS system fonts and Core Graphics, offline."""
import base64
import json
import math
import subprocess
from pathlib import Path

from src.g3_windows import COMP, TIMES

NAVY, MUTED, GRID, PAPER = "132F47", "475F73", "DBE3E9", "FFFFFF"
TEAL, PALE, ORANGE, BLUE = "007D75", "E6F4F1", "C45A20", "3959A6"
LIGHT = "9FD7CB"


class Canvas:
    def __init__(self, n, title, subtitle, height=660):
        self.width, self.height, self.marks = 1000, height, []
        self.rect(0, 0, self.width, height, PAPER)
        self.rect(44, 29, 5, 17, TEAL)
        self.text(60, 43, f"ETHEREUM    /    G3      {n:02d}", 14, TEAL, bold=True)
        self.text(956, 43, "2026.12.04    ·    UTC", 14, MUTED, "right")
        self.text(44, 87, title, 31, bold=True)
        self.text(44, 117, subtitle, 16, MUTED)
        self.line([44, 137, 956, 137], GRID)

    def mark(self, kind, pts, ink, size=1, opacity=1, **extra):
        self.marks.append(dict(kind=kind, points=pts, ink=ink, size=size, opacity=opacity, **extra))

    def text(self, x, y, text, size=15, ink=NAVY, align="left", bold=False):
        self.mark("text", [x, y], ink, size, text=text, align=align, bold=bold)

    def rect(self, x, y, w, h, ink):
        self.mark("rect", [x, y, w, h], ink)

    def line(self, coords, ink, width=1):
        self.mark("line", coords, ink, width)

    def dot(self, x, y, ink, radius=2, opacity=1):
        self.mark("dot", [x, y], ink, radius, opacity)

    def key(self, x, y, ink, text):
        self.rect(x, y-11, 11, 11, ink)
        self.text(x+17, y, text, 14, MUTED)

    def end(self, note):
        self.line([44, self.height-58, 956, self.height-58], GRID)
        self.text(44, self.height-26, note, 14, MUTED)
        return dict(width=self.width, height=self.height, marks=self.marks)


def time_grid(c, box, ticks, unit="", log=False, labels=True):
    x, y, w, h = box
    transform = math.log1p if log else float

    def px(t):
        return x + (t + 3600) * w / 7200

    def py(v):
        lo, hi = transform(ticks[0]), transform(ticks[-1])
        return y + h * (1 - (transform(v) - lo) / (hi - lo))

    c.rect(px(-600), y, px(600)-px(-600), h, PALE)
    for v in ticks:
        c.line([x, py(v), x+w, py(v)], GRID)
        c.text(x-11, py(v)+5, f"{v:,}{unit}", 13, MUTED, "right")
    c.line([px(0), y, px(0), y+h], "74989B", 1.2)
    if labels:
        for minute in range(-60, 61, 15 if w > 500 else 30):
            c.text(px(minute*60), y+h+23, f"{minute:+d}" if minute else "0", 14, MUTED, "center")
    return px, py


def timeline_chart(rows):
    c = Canvas(1, "ETH 가격과 청산 거래, 블록 가치",
               "기준점 22:48:49 UTC 전후 60분    /    1분 단위    /    음영은 집중 구간 ±10분", 960)
    c.text(44, 173, "Binance 현물 ETHUSDT  ·  USDT", 18, bold=True)
    c.key(632, 171, NAVY, "분별 종가")
    c.key(752, 171, "84ACCB", "분 내 1초 종가 최저–최고")
    ticks = list(range(1300, 1551, 50))
    px, py = time_grid(c, (104, 199, 824, 180), ticks)
    line = []
    for r in rows:
        if not ticks[0] <= r["min_1s_close"] <= r["ethusdt_close"] <= r["max_1s_close"] <= ticks[-1]:
            raise ValueError("invalid price range")
        x = px(r["stop_s"])
        c.line([x, py(r["min_1s_close"]), x, py(r["max_1s_close"])], "84ACCB", 2.4)
        line.extend([x, py(r["ethusdt_close"])])
    c.line(line, NAVY, 2.1)
    for r in rows:
        if r["stop_s"] in (-600, 0):
            x, y = px(r["stop_s"]), py(r["ethusdt_close"])
            c.dot(x, y, ORANGE, 4.2)
            c.text(x-7, y-11 if r["stop_s"] else y+15, f"{r['ethusdt_close']:,.2f}",
                   15, ORANGE, "right", True)
    c.text(44, 442, "L1 청산 실행 거래  ·  건", 18, bold=True)
    c.key(656, 440, LIGHT, "전체 높이 · 넓은 정의")
    c.key(839, 440, TEAL, "그중 좁은 정의")
    for h, key, ticks, top, ink in [(155, "broad_l1_tx", [0, 20, 40, 60], 464, LIGHT),
                                    (155, "v_sum_eth", [0, 200, 400, 600], 693, BLUE)]:
        if key == "v_sum_eth":
            c.text(44, top-22, "블록 가치 V  ·  ETH", 18, bold=True)
        px, py = time_grid(c, (104, top, 824, h), ticks)
        for r in rows:
            if r[key] is None:
                continue
            x = px(r["start_s"]+30)
            y = py(r[key])
            c.rect(x-2.85, y, 5.7, top+h-y, ink)
            if key == "broad_l1_tx":
                yn = py(r["narrow_l1_tx"])
                c.rect(x-2.85, yn, 5.7, top+h-yn, TEAL)
        peak = max(rows, key=lambda r: r[key])
        v = float(peak[key])
        label = f"{int(v)}건" if key == "broad_l1_tx" else f"{v:.2f} ETH"
        c.text(px(peak["start_s"]+30)-10, py(v)-5, label, 15, NAVY, "right", True)
    c.text(516, 894, "기준점으로부터 경과 시간 (분)", 14, MUTED, "center")
    return c.end("주황색 점은 하락 구간 양 끝의 종가    ·    막대는 분별 합계    ·    V = 직접 입금 + 우선순위 수수료")


def deposit_chart(rows, transactions):
    c = Canvas(2, "해부 블록의 직접 입금과 상위 10개 거래",
               "넓은 정의 기준    /    비중과 누적 비중의 분모는 각 블록의 직접 입금 합계", 812)
    colors = [TEAL, ORANGE, "A9B8C6"]
    labels = ["L1 청산 실행", "L2 담보 매입만", "L1·L2 없음"]
    for x, label, color in zip([44, 210, 390], labels, colors):
        c.key(x, 172, color, label)
    c.line([500, 199, 500, 732], GRID)
    for role, left in zip("AB", [44, 524]):
        parts = [r for r in rows if r["role"] == role and r["definition"] == "broad"]
        ranked = [t for t in transactions if t["role"] == role and t["top_10"]]
        r = parts[0]
        c.text(left, 216, f"{role}    블록 {r['block_number']}", 21, bold=True)
        c.text(left+432, 216, f"{r['block_dep_tx_count']}건   ·   {r['block_dep_wei']/10**18:,.6f} ETH",
               16, NAVY, "right", True)
        x = left
        for part, color in zip(parts, colors):
            w = float(part["share"]) * 432
            c.rect(x, 235, w, 22, color)
            x += w
        for x, part, color, name in zip([0, 146, 292], parts, colors, ("L1", "L2만", "없음")):
            c.key(left+x, 282, color, f"{name}   {float(part['share']):.2%}")
        columns = [(18, "순위"), (93, "해시 앞자리"), (194, "프로토콜"), (283, "입금 ETH"),
                   (356, "비중"), (432, "누적 비중")]
        for x, label in columns:
            c.text(left+x, 326, label, 13, MUTED, "right")
        c.line([left, 337, left+432, 337], GRID)
        for t in ranked:
            i = t["rank"]
            y = 363 + (i-1)*35
            color = colors[0 if t["broad_l1"] else 1 if t["broad_l2"] else 2]
            name = t["broad_l1_protocols"] or t["broad_l2_protocols"] or "—"
            if t["broad_l1"] != t["narrow_l1"]:
                name += "*"
            if i == 1:
                c.rect(left, y-24, 432, 34, PALE)
            c.rect(left+104, y-10, 8, 10, color)
            fields = [str(i), t["tx_hash"][:8], name, f"{t['deposit_eth']:.6f}",
                      f"{float(t['share']):.4%}", f"{float(t['cumulative_share']):.4%}"]
            for (x, _), value in zip(columns, fields):
                c.text(left+x, y, value, 13.5, NAVY, "right", i == 1)
            c.line([left, y+11, left+432, y+11], GRID)
        c.text(left, 724, f"나머지 {r['block_dep_tx_count']-len(ranked)}건", 15, MUTED)
        c.text(left+432, 724, f"{float(1-r['block_top_10_share']):.4%}", 16, NAVY, "right", True)
    return c.end("* 넓은 정의에만 해당하는 L1 거래    ·    프로토콜은 허용 목록의 이벤트 기준    ·    순위는 직접 입금액 내림차순")


def competition_chart(rows):
    c = Canvas(3, "BloXroute Regulated의 입찰 경쟁 지표",
               "블록별 관측값    /    기준점 22:48:49 UTC 전후 60분    /    음영은 집중 구간 ±10분", 975)
    specs = [("빌더 공개키 수", [0, 10, 20, 30, 40], False),
             ("상위 두 공개키의 상대 격차 (%)", [0, 1, 10, 100], True),
             ("선두 교체 횟수  ·  공개키별 최고가", [0, 5, 30, 200], True),
             ("선두 교체 횟수  ·  공개키별 최신가", [0, 10, 100, 1200], True)]
    for x, mode, label, ink in zip([98, 577], TIMES, ["채택 입찰 기록 시각", "슬롯 시작 시각"], [TEAL, BLUE]):
        c.text(x, 174, label, 20, ink, bold=True)
        for i, (metric, spec) in enumerate(zip(COMP, specs)):
            title, ticks, log = spec
            y = 233 + i*168
            key = f"br_{mode}_{metric}"
            valid = [r for r in rows if r[key] is not None]
            c.text(x, y-17, title, 15, bold=True)
            c.text(x+360, y-17, f"n = {len(valid):,}", 14, MUTED, "right")
            px, py = time_grid(c, (x, y, 360, 107), ticks, log=log, labels=i == 3)
            for r in valid:
                val = float(r[key]) * (100 if metric == "gap" else 1)
                if not 0 <= val <= ticks[-1]:
                    raise ValueError(f"out of plotting range {metric} {val}")
                c.dot(px(r["offset_s"]), py(val), ink, 2.1 if mode == "adopted" else 1.8, .78)
    c.text(510, 897, "기준점으로부터 경과 시간 (분)", 14, MUTED, "center")
    return c.end("공개키 수는 선형, 격차·교체 횟수는 log(1 + 값) 눈금    ·    결측은 점을 생략    ·    선두 교체는 각 평가 시각 직전 2초")


def payout_chart(rows):
    c = Canvas(4, "C1 블록의 제안자 지급 비율 분포",
               "세로축은 구간별 C1 블록 비중    /    비교군은 각 주의 분포를 같은 가중치로 평균", 742)
    c.key(44, 171, TEAL, "사건")
    c.key(151, 171, "8DA2C5", "비교 4주 평균")
    for x, method, title in [(95, "gross", "총수취 기준   Pay / V"), (574, "net", "순수취 기준   Pay / (V − Ref)")]:
        c.text(x, 209, title, 18, bold=True)
        for y, period, subtitle in [(274, "focus", "집중 ±10분"), (494, "full", "전체 ±60분")]:
            sample = [r for r in rows if r["denominator"] == method and r["period"] == period]
            n = next(r["n"] for r in sample if r["sample"] == "event")
            c.text(x, y-20, subtitle, 16, bold=True)
            c.text(x+369, y-20, f"사건 n = {n:,}", 14, MUTED, "right")
            h, w = 132, 369
            for t in (0, 10, 20, 30):
                yy = y + h * (1 - t/30)
                c.line([x, yy, x+w, yy], GRID)
                c.text(x-8, yy+4, f"{t}%", 13, MUTED, "right")
            for i in range(-1, 11):
                xx = x + (i+1.5)*w/12
                c.text(xx, y+h+22, "<0" if i == -1 else ">100" if i == 10 else str(i*10),
                       12, MUTED, "center")
                for category, dx, color in [("event", -11.5, TEAL), ("weekly_mean", 1, "8DA2C5")]:
                    v, = [float(r["share"]) for r in sample if r["sample"] == category and r["bin_index"] == i]
                    if v > .3:
                        raise ValueError("share exceeds axis")
                    c.rect(xx+dx, y+h-h*v/.3, 10.5, h*v/.3, color)
    c.text(510, 673, "지급 비율 구간의 하한 (%)", 14, MUTED, "center")
    return c.end("구간 폭 10%p    ·    90 구간은 100% 포함    ·    0% 미만과 100% 초과는 양쪽 끝에 따로 표시")


def render(tables, transactions):
    charts = [timeline_chart(tables["figure-1-timeline"]),
              deposit_chart(tables["figure-2-deposits"], transactions),
              competition_chart(tables["figure-3-competition"]), payout_chart(tables["figure-4-payout"])]
    return render_charts(dict(zip(tables, charts)))


def render_charts(named):
    charts = list(named.values())
    proc = subprocess.run(["/usr/bin/swift", str(Path(__file__).with_name("g3_render.swift"))],
                          input=json.dumps(charts, allow_nan=False).encode(), stdout=subprocess.PIPE,
                          check=True)
    images = json.loads(proc.stdout)
    if len(images) != len(charts):
        raise ValueError("incomplete PNG set")
    return {k: base64.b64decode(image) for k, image in zip(named, images)}
