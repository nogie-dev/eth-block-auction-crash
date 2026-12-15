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
        return y + h * (1 - transform(v) / transform(ticks[-1]))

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
    c = Canvas(1, "청산 거래와 블록 가치", "기준점 22:48:49 UTC 전후 60분    /    1분 합계    /    음영은 집중 구간 ±10분", 700)
    c.text(44, 173, "L1 청산 실행 거래  ·  건", 18, bold=True)
    c.key(656, 171, LIGHT, "전체 높이 · 넓은 정의")
    c.key(839, 171, TEAL, "그중 좁은 정의")
    for h, key, ticks, top, ink in [(155, "broad_l1_tx", [0, 20, 40, 60], 195, LIGHT),
                                      (155, "v_sum_eth", [0, 200, 400, 600], 424, BLUE)]:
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
    c.text(516, 629, "기준점으로부터 경과 시간 (분)", 14, MUTED, "center")
    return c.end("ETH/USDT 가격    ·    입력 CSV에 가격 열이 없어 미표시      /      V = 직접 입금 + 우선순위 수수료")


def deposit_chart(rows):
    c = Canvas(2, "해부 블록의 직접 입금 구성", "Q5 선정 블록    /    각 블록의 직접 입금액을 100%로 환산    /    넓은 정의", 630)
    colors = [TEAL, ORANGE, "A9B8C6"]
    labels = ["L1 거래", "L2만 있는 거래", "L1·L2 없는 거래"]
    for x, label, color in zip([44, 225, 451], labels, colors):
        c.key(x, 172, color, label)
    for role, y in zip("AB", [218, 399]):
        parts = [r for r in rows if r["role"] == role and r["definition"] == "broad"]
        if not parts:
            continue
        r = parts[0]
        c.text(44, y, f"{role}    블록 {r['block_number']}", 21, bold=True)
        c.text(956, y, f"입금 거래 {r['block_dep_tx_count']}건     /     {r['block_dep_wei']/10**18:,.6f} ETH",
               17, NAVY, "right", True)
        x = 44
        for part, color in zip(parts, colors):
            w = float(part["share"]) * 912
            c.rect(x, y+17, w, 30, color)
            x += w
        for x, part, color, label in zip([44, 357, 674], parts, colors, labels):
            c.key(x, y+80, color, label)
            c.text(x, y+108, f"{float(part['deposit_eth']):,.6f} ETH    ·    {float(part['share']):.2%}",
                   17, bold=True)
        if role == "A":
            c.line([44, y+137, 956, y+137], GRID)
    return c.end("거래 단위 태그별 합계    ·    입력 CSV에는 개별 입금 거래 해시와 프로토콜 열이 없음")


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


def render(tables):
    charts = [fn(table) for fn, table in zip((timeline_chart, deposit_chart, competition_chart,
                                             payout_chart), tables.values())]
    proc = subprocess.run(["/usr/bin/swift", str(Path(__file__).with_name("g3_render.swift"))],
                          input=json.dumps(charts, allow_nan=False).encode(), stdout=subprocess.PIPE,
                          check=True)
    images = json.loads(proc.stdout)
    if len(images) != len(charts):
        raise ValueError("incomplete PNG set")
    return {k: base64.b64decode(image) for k, image in zip(tables, images)}
