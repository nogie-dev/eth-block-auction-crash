"""Exact CSV extracts and bin definitions shared by the four static figures."""
from datetime import datetime, timedelta, timezone
from fractions import Fraction as F
from statistics import mean

from src.g3_windows import COMP, ETH, TIMES, divided, select


def anchor(rows):
    times = {datetime.fromisoformat(r["slot_start_utc"].replace("Z", "+00:00"))
             - timedelta(seconds=r["offset_s"]) for r in rows}
    stamp, = times
    return stamp.astimezone(timezone.utc)


def timeline(event, prices):
    zero = anchor(event)
    sample = [p for p in prices if p["window"] == "event"]
    if [p["start_s"] for p in sample] != list(range(-3600, 3600, 60)):
        raise ValueError("event prices do not cover each minute exactly once")
    result = []
    for p in sample:
        start = p["start_s"]
        rows = [r for r in event if start <= r["offset_s"] < start + 60]
        stamp = zero + timedelta(seconds=start)
        if (p["start_utc"] != stamp.strftime("%Y-%m-%dT%H:%M:%SZ") or
                p["stop_s"] != start+60 or p["seconds"] != 60):
            raise ValueError("unaligned price and slot intervals")
        result.append(dict(start_utc=p["start_utc"], start_s=start, stop_s=start+60,
                           blocks=len(rows), ethusdt_close=p["ethusdt_close"], price_status="observed",
                           close_utc=p["close_utc"], min_1s_close=p["min_1s_close"], max_1s_close=p["max_1s_close"],
                           broad_l1_tx=sum(r["broad_l1_tx"] for r in rows) if rows else None,
                           narrow_l1_tx=sum(r["narrow_l1_tx"] for r in rows) if rows else None,
                           v_sum_eth=F(sum(r["v_wei"] for r in rows), ETH) if rows else None))
    return result


def decomposition(pair, transactions):
    records = []
    for role, r in zip("AB", pair):
        dep = r["dep_wei"]
        group = [t for t in transactions if t["role"] == role]
        for scope in ("broad", "narrow"):
            first = r[scope + "_l1_dep_wei"]
            second = r[scope + "_l2_only_dep_wei"]
            parts = {"l1": first, "l2_only": second, "neither": dep - first - second}
            if min(parts.values()) < 0 or sum(parts.values()) != dep:
                raise ValueError("deposits do not reconcile")
            categories = {k: [] for k in parts}
            for t in group:
                kind = "l1" if t[scope+"_l1"] else "l2_only" if t[scope+"_l2"] else "neither"
                categories[kind].append(t)
            for label, amount in parts.items():
                subset = categories[label]
                if sum(t["deposit_wei"] for t in subset) != amount:
                    raise ValueError(f"anatomy {role} {scope} {label} deposits do not reconcile")
                records.append(dict(role=role, block_number=r["block_number"], definition=scope,
                                    category=label, deposit_wei=amount, deposit_eth=F(amount, ETH),
                                    deposit_tx_count=len(subset),
                                    share=divided(amount, dep), block_dep_wei=dep,
                                    block_dep_tx_count=r["dep_tx_count"], block_sources=r["dep_sources"],
                                    largest_source_share=r["dep_largest_source_share"],
                                    block_top_1_share=group[0]["share"],
                                    block_top_10_share=group[9]["cumulative_share"],
                                    tx_detail_status="reconciled"))
    return records


def competition(event):
    records = []
    for r in event:
        point = {k: r[k] for k in ("slot", "slot_start_utc", "offset_s", "block_number",
                                    "br_adopted_offset_ms")}
        for when in TIMES:
            for name in COMP:
                key = f"br_{when}_{name}"
                point[key] = r[key]
        records.append(point)
    return records


def payout_bin(value):
    if value < 0:
        return -1
    if value > 1:
        return 10
    return min(9, value * 10 // 1)


def payout_distribution(by_day):
    """Fractions of C1 blocks. Each comparison week receives one quarter of the weight."""
    records = []
    for period in ("focus", "full"):
        for method, key in (("gross", "v_wei"), ("net", "net_wei")):
            days = []
            for day, rows in by_day.items():
                sample = [r for r in select(rows, period) if r["block_class"] == "C1" and r[key]]
                bins = [payout_bin(F(r["pay_wei"], r[key])) for r in sample]
                shares = [F(bins.count(i), len(sample)) for i in range(-1, 11)]
                if sum(shares) != 1:
                    raise ValueError("incomplete distribution")
                days.append(shares)
                for i, share in enumerate(shares, -1):
                    records.append(dict(period=period, denominator=method, date_utc=day,
                                        sample=rows[0]["window"], bin_index=i,
                                        bin_count=bins.count(i), n=len(bins), share=share))
            for i, group in enumerate(zip(*days[1:]), -1):
                records.append(dict(period=period, denominator=method, date_utc=None,
                                    sample="weekly_mean", bin_index=i, bin_count=None, n=None,
                                    share=mean(group)))
    return records


def chart_tables(days, pair, sources):
    event = next(iter(days.values()))
    return {"figure-1-timeline": timeline(event, sources["price-series"]),
            "figure-2-deposits": decomposition(pair, sources["anatomy-txs"]),
            "figure-3-competition": competition(event), "figure-4-payout": payout_distribution(days)}
