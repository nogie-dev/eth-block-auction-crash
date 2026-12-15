"""G3 phase 2. Offline interval summaries, Q5 selection and ranks from the frozen CSV."""
import csv
import hashlib
import io
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction as F
from pathlib import Path
from statistics import mean, median

ROOT = Path(__file__).resolve().parents[1]
DERIVED = ROOT / "data/derived"
INPUT = DERIVED / "block-metrics.csv"
FROZEN = "38c0f351f25bdd35c38536a0110ae78128c2703f9e41aac8b62b6c080f8b7468"
ETH = 10**18
WINDOWS = {"focus": (-600, 600), "decline": (-600, 0), "after": (0, 600),
           "full": (-3600, 3600), "before60": (-3600, 0), "after60": (0, 3600)}
SHIFTS = (-300, -60, 0, 60, 300)
COMP = ("n_pk", "gap", "lc_max", "lc_latest")
SCOPES = ("broad", "narrow")
TIMES = ("adopted", "start")


def load_blocks(path=INPUT):
    body = path.read_bytes()
    if hashlib.sha256(body).hexdigest() != FROZEN:
        raise ValueError("G3 input differs from reports/g3-block-metrics.md")
    blocks = list(csv.DictReader(io.StringIO(body.decode("utf-8"))))
    for r in blocks:
        for k, v in r.items():
            if not v:
                r[k] = None
            elif v.lstrip("-").isdigit():
                r[k] = int(v)
            elif k.endswith(("_share", "_ratio", "_gap")):
                r[k] = F(v)
        if r["v_wei"] != r["dep_wei"] + r["p_wei"]:
            raise ValueError("inconsistent V")
        if (r["block_class"] == "C1") != bool(r["pay_wei"]):
            raise ValueError("inconsistent payment")
    if any(len({r[k] for r in blocks}) != len(blocks) for k in ("slot", "block_number", "block_hash")):
        raise ValueError("duplicate canonical row")
    return blocks


def split_days(rows):
    labels = {r["date_utc"]: r["window"] for r in rows}
    event, = (d for d, label in labels.items() if label == "event")
    controls = sorted(d for d, label in labels.items() if label == "control")
    if len(controls) != 4:
        raise ValueError("expected four controls")
    return {d: [r for r in rows if r["date_utc"] == d] for d in [event, *controls]}


def select(rows, name, shift=0):
    left, right = WINDOWS[name]
    if left + shift < -3600 or right + shift > 3600:
        raise ValueError("requested interval extends beyond the frozen CSV")
    return [r for r in rows if left + shift <= r["offset_s"] < right + shift]


def divided(x, y):
    return F(x, y) if y else None


def mid(values):
    values = [F(x) for x in values if x is not None]
    return median(values) if values else None


def summarize(rows):
    c1 = [r for r in rows if r["block_class"] == "C1"]
    dep = sum(r["dep_wei"] for r in rows)
    classes = Counter(r["block_class"] for r in rows)
    out = dict(blocks=len(rows), **{k: classes[k] for k in ("C1", "C2", "C3", "C4")})
    out.update(dep_eth=F(dep, ETH), v_sum_eth=F(sum(r["v_wei"] for r in rows), ETH),
               v_median_eth=mid(F(r["v_wei"], ETH) for r in rows))
    for scope in SCOPES:
        prefix = scope + "_l1"
        amt = sum(r[prefix + "_dep_wei"] for r in rows)
        out[prefix + "_tx"] = sum(r[prefix + "_tx"] for r in rows)
        out[prefix + "_dep_eth"] = F(amt, ETH)
        out[prefix + "_dep_share"] = divided(amt, dep)
        out[scope + "_l2_tx"] = sum(r[scope + "_l2_tx"] for r in rows)
        out[scope + "_l2_only_tx"] = sum(r[scope + "_l2_only_tx"] for r in rows)
    paid = sum(r["pay_wei"] for r in c1)
    out["c1_pay_eth"] = F(paid, ETH)
    for label, key in (("gross", "v_wei"), ("net", "net_wei")):
        denom = sum(r[key] for r in c1)
        out[f"c1_{label}_eth"] = F(denom, ETH)
        out[f"{label}_ratio"] = divided(paid, denom)
        out[f"{label}_median"] = mid(divided(r["pay_wei"], r[key]) for r in c1)
    out["c1_negative_net"] = sum(r["net_wei"] < 0 for r in c1)
    for mode in TIMES:
        prefix = "br_" + mode + "_"
        for key in COMP:
            field = prefix + key
            if key == "gap":
                vals = [divided(r[field + "_wei"], r[prefix + "top_wei"]) for r in rows
                        if r[field] is not None]
            else:
                vals = [r[field] for r in rows if r[field] is not None]
            out[field + "_obs"] = len(vals)
            out[field + "_median"] = mid(vals)
            out[field + "_mean"] = mean(map(F, vals)) if vals else None
    return out


def compare(event, controls, baseline):
    if len(controls) != 4 or any(x is None for x in controls):
        raise ValueError("incomplete four-week benchmark")
    avg = mean(map(F, controls))
    delta = event - avg if event is not None else None
    sign = None if delta is None else (delta > 0) - (delta < 0)
    return dict(event=event, control_mean=avg, control_min=min(controls), control_max=max(controls),
                difference=delta, sign=sign,
                reversed=int(baseline * sign < 0) if None not in (baseline, sign) else None,
                sign_changed=int(baseline != sign) if None not in (baseline, sign) else None)


def intervals(by_day):
    summary, contrasts = [], []
    for name, (lo, hi) in WINDOWS.items():
        baseline = {}
        shifts = (0, -300, -60, 60, 300) if max(abs(lo), abs(hi)) <= 600 else (0,)
        for shift in shifts:
            meta = dict(period=name, shift_s=shift, start_s=lo+shift, stop_s=hi+shift)
            stats = []
            for day, rows in by_day.items():
                record = summarize(select(rows, name, shift))
                stats.append(record)
                summary.append(dict(**meta, date_utc=day, window=rows[0]["window"], **record))
            for key, value in stats[0].items():
                control = [item[key] for item in stats[1:]]
                result = compare(value, control, baseline.get(key, 0))
                if shift == 0:
                    baseline[key] = result["sign"]
                    result["sign_changed"] = result["reversed"] = 0
                contrasts.append(dict(**meta, metric=key, **result))
    return summary, contrasts


def match(focus):
    pool = [r for r in focus if r["block_class"] == "C1"]
    peak = max(r["delivered_wei"] for r in pool)
    a, = [r for r in pool if r["delivered_wei"] == peak]
    limit = max(F(2), F(a["broad_l1_tx"], 10))

    def distance(r):
        return abs(a["broad_l1_tx"] - r["broad_l1_tx"]), abs(a["block_number"] - r["block_number"])

    candidates = sorted([r for r in pool if r != a], key=distance)
    b = candidates[0] if candidates and distance(candidates[0])[0] <= limit else None
    if b and len(candidates) > 1 and distance(b) == distance(candidates[1]):
        raise ValueError("Q5 unresolved double tie")
    audit = []
    for i, r in enumerate([a, *candidates]):
        gap, separation = distance(r)
        audit.append(dict(role="A" if r is a else "B" if r is b else "candidate",
                          candidate_rank=i if i else None, block_number=r["block_number"],
                          slot=r["slot"], offset_s=r["offset_s"], delivered_wei=r["delivered_wei"],
                          broad_l1_tx=r["broad_l1_tx"], narrow_l1_tx=r["narrow_l1_tx"],
                          l1_distance=gap, block_distance=separation, max_l1_distance=limit))
    return ([a, b] if b else [a]), audit


def doubled_ranks(values):
    """Twice the average one-based rank, including ties."""
    order = sorted(range(len(values)), key=values.__getitem__)
    ranks = [None] * len(order)
    begin = 0
    while begin < len(order):
        end = begin + 1
        while end < len(order) and values[order[begin]] == values[order[end]]:
            end += 1
        for i in order[begin:end]:
            ranks[i] = begin + 1 + end
        begin = end
    return ranks


def spearman(x, y):
    if len(x) != len(y):
        raise ValueError("unpaired ranks")
    a, b = ([v - len(x) - 1 for v in doubled_ranks(seq)] for seq in (x, y))
    denom = sum(v*v for v in a) * sum(v*v for v in b)
    return Decimal(sum(i*j for i, j in zip(a, b))) / Decimal(denom).sqrt() if denom else None


def correlations(focus):
    c1 = [r for r in focus if r["block_class"] == "C1"]
    results = []
    for scope in SCOPES:
        x = scope + "_l1_tx"
        nonzero = sum(r[x] > 0 for r in c1)
        for y in ("delivered_wei", "v_wei"):
            rho = spearman([r[x] for r in c1], [r[y] for r in c1]) if nonzero >= 30 else None
            results.append(dict(x=x, y=y, c1_n=len(c1), positive_l1_c1=nonzero, rho=rho))
    return results


def number(x, digits=18):
    if isinstance(x, F):
        with localcontext() as ctx:
            ctx.prec = 55
            return f"{Decimal(x.numerator) / x.denominator:.{digits}f}"
    return x


def csv_bytes(records):
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=list(records[0]), lineterminator="\n")
    writer.writeheader()
    for row in records:
        writer.writerow({k: number(v, 19 if k.endswith("_eth") else 18) for k, v in row.items()})
    return buf.getvalue().encode()
