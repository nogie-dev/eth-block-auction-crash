"""Small multiples of the observed relay bid streams. No padding beyond observed times."""
import csv
import math
from collections import defaultdict

from src.g3_charts import BLUE, GRID, MUTED, NAVY, ORANGE, PAPER, TEAL, Canvas
from src.g3_windows import DERIVED, ETH

BR, UNION = "BloXroute Regulated", "cross_relay"
DAY = "2026.12.04   /   22:48:49 UTC ±10분"
DATES = "2026.11–12   /   22:48:49 UTC ±10분"


class Panel(Canvas):
    def __init__(self, tag, title, subtitle, height, date=DAY):
        super().__init__(0, title, subtitle, height)
        for m in self.marks:
            if m.get("text", "").startswith("ETHEREUM"):
                m["text"] = f"ETHEREUM    /    G3  확장      {tag}"
            if m.get("text", "").endswith("UTC"):
                m["text"] = date

    def finish(self, note, source="Xatu  ·  정규 블록과 실행 기록"):
        self.text(44, self.height-26, source, 14, TEAL, bold=True)
        self.text(956, self.height-26, note, 14, MUTED, "right")
        self.line([44, self.height-58, 956, self.height-58], GRID)
        return dict(width=self.width, height=self.height, marks=self.marks)


def read(name):
    with (DERIVED/(name+".csv")).open() as stream:
        return list(csv.DictReader(stream))


def cases():
    return [r for r in read("auction-summary")+read("auction-control")
            if r["posthoc"] == "1" or r["rule_cases"]]


def streams(selected):
    import pyarrow.parquet as pq
    result = defaultdict(dict)
    bids = pq.ParquetFile(DERIVED/"auction-bids.parquet")
    wanted = {int(r["block_number"]) for r in selected}
    for i in range(bids.num_row_groups):
        key = bids.read_row_group(i, columns=["block_number", "relay"])
        n, relay = key.column(0)[0].as_py(), key.column(1)[0].as_py()
        if n not in wanted:
            continue
        if relay in result[n] or any(len(set(col.to_pylist())) != 1 for col in key.columns):
            raise ValueError("expected one complete stream per row group")
        d = bids.read_row_group(i, columns=["offset_ms", "max_top_wei", "latest_top_wei",
                                            "canonical", "value_wei"]).to_pydict()
        if sorted(d["offset_ms"]) != d["offset_ms"]:
            raise ValueError("unordered replay")
        result[n][relay] = d
    for r in selected:
        group = result[int(r["block_number"])]
        if (len(group)-1 != int(r["observed_relays"]) or
                len(group[UNION]["offset_ms"]) != int(r["cross_relay_distinct"]) or
                len(group[BR]["offset_ms"]) != int(r["br_observed_bids"])):
            raise ValueError("incomplete coverage")
    return result


def legend(c):
    c.key(44, 167, BLUE, "누적 최고가")
    c.key(178, 167, ORANGE, "공개키별 최신가 중 최고")
    c.dot(398, 162, TEAL, 5)
    c.text(412, 167, "정규 해시 입찰", 14, MUTED)
    c.text(956, 167, "세로  ETH  ·  가로  슬롯 시작 대비 ms", 14, MUTED, "right")


def limits(rows):
    t0 = min(min(r["offset_ms"]) for r in rows)
    t1 = max(max(r["offset_ms"]) for r in rows)
    return min(-1000, math.floor(t0/1000)*1000), max(1000, math.ceil(t1/1000)*1000)


def plot(c, title, d, box, bounds):
    x, y, w, h = box
    a, b = bounds
    ts = d["offset_ms"]
    top = max(float(max(d["max_top_wei"]))/ETH, 1e-9)
    px = lambda t: x+w*(t-a)/(b-a)
    py = lambda v: y+h*(1-float(v)/ETH/top)
    c.text(x-52, y-18, title, 17, bold=True)
    c.text(x+w, y-18, f"{len(ts):,}건", 14, MUTED, "right")
    for k in (0, .5, 1):
        c.line([x, y+h*k, x+w, y+h*k], GRID)
    c.text(x-8, y+4, f"{top:.4g}", 12, MUTED, "right")
    c.text(x-8, y+h+4, "0", 12, MUTED, "right")
    step = max(1000, math.ceil((b-a)/1000/(w/73))*1000)
    for t in range(math.ceil(a/step)*step, b+1, step):
        c.line([px(t), y, px(t), y+h], "88A6AE" if t == 0 else GRID)
        c.text(px(t), y+h+19, str(t), 12, MUTED, "center")
    for name, ink, width in [("max_top_wei", BLUE, 3.7), ("latest_top_wei", ORANGE, 1.55)]:
        old = d[name][0]
        line = [px(ts[0]), py(old)]
        for t, v in zip(ts, d[name]):
            if old != v:
                line.extend([px(t), py(old), px(t), py(v)])
                old = v
        line.extend([px(ts[-1]), py(old)])
        c.line(line, ink, width)
        if ts[0] == ts[-1]:
            c.dot(px(ts[0]), py(old), ink, width)
    for t, hit, value in zip(ts, d["canonical"], d["value_wei"]):
        if hit:
            c.dot(px(t), py(value), PAPER, 6)
            c.dot(px(t), py(value), TEAL, 4.4)


def label(r):
    return " · ".join(filter(None, [r["rule_cases"], "사후 선정" if r["posthoc"] == "1" else ""]))


def auctions(rows):
    data = streams(rows)
    charts = {}
    for r in rows:
        n = int(r["block_number"])
        group = data[n]
        names = sorted(set(group)-{UNION}, key=lambda s: (s != BR, s))
        across = (len(names)+1)//2
        c = Panel("BIDS", f"블록 {n}의 관측 입찰    /    {label(r)}",
                  f"슬롯 {r['slot']}    ·    릴레이 {len(names)}곳    ·    패널별 세로축 범위가 다름    ·    관측한 첫 입찰부터 마지막 입찰까지",
                  300+202*(across+1), r["date_utc"].replace("-", ".")+"   /   UTC")
        legend(c)
        bounds = limits(group.values())
        for i, name in enumerate(names):
            plot(c, name, group[name], (96+469*(i % 2), 222+202*(i//2), 375, 116), bounds)
        if len(names) % 2:
            c.text(518, 248+202*(across-1), "BloXroute Regulated  ·  정규 해시", 16, bold=True)
            c.text(518, 282+202*(across-1), f"{int(r['br_adopted_offset_ms']):+,} ms    /    "
                   f"{int(r['br_adopted_wei'])/ETH:,.6f} ETH", 21, TEAL, bold=True)
            c.text(518, 311+202*(across-1), "각 패널의 시간은 릴레이 기록 기준", 14, MUTED)
        plot(c, "수집된 릴레이의 합   ·   중복 제거", group[UNION], (96, 222+202*across, 844, 144), bounds)
        charts[f"auction-{n}"] = c.finish("전체 경매와 제안자 선택 시각은 미관측    ·    같은 ms의 실제 순서는 미확정",
                                         "Xatu  ·  릴레이별 입찰")
    reps = [r for r in rows if r["representative"] == "1"]
    c = Panel("06", "대표 블록의 입찰가 변화", f"{BR}    ·    대표 {len(reps)}개 블록    ·    세로축은 각 블록의 관측 최고가까지",
              264+166*len(reps), DATES)
    legend(c)
    bounds = limits([data[int(r["block_number"])][BR] for r in reps])
    for i, r in enumerate(reps):
        n = int(r["block_number"])
        plot(c, f"{n}    /    {label(r)}    ·    {r['date_utc']}    ·    정규 해시 {int(r['br_adopted_offset_ms']):+} ms",
             data[n][BR], (96, 218+i*166, 844, 90), bounds)
    charts["ext-06-auctions"] = c.finish("기록 시각은 릴레이 기준    ·    전체 경매와 제안자 선택 시각은 미관측", "Xatu  ·  릴레이 입찰")
    return charts
