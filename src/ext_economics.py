"""Offline builder-side economics at fee-recipient address granularity, not operator returns."""
import argparse
import csv
from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
from statistics import median

from src.ext_evidence import REPORT, emit
from src.ext_market import concentration, grouped, source
from src.ext_outflows import CODES
from src.g3_windows import DERIVED, ETH, SHIFTS, csv_bytes, divided, load_blocks, mid, select, spearman, split_days

FLOW_SHA = "86d510d8e7ab817c1a965ebfb26f91364dbcd1adda08e620bb54e9ee55ff7f4e"
METHODS = {"gross": (), "adjusted": ("r1",), "r1_r2": CODES[:2], "r1_r2_r3": CODES[:3],
           "safe_only": ("r3",), "net": CODES}
PERIODS = ("focus", "decline", "after", "full")
BUILDERNET = "0xdadb0d80178819f2319190d340ce9a924f783711"  # reports/literature-review.md L8


def flows():
    path = DERIVED/"builder-outflows.csv"
    if sha256(path.read_bytes()).hexdigest() != FLOW_SHA:
        raise ValueError("unverified Ref extract")
    totals = defaultdict(Counter)
    with path.open() as stream:
        for t in csv.DictReader(stream):
            if t["method"] != "terminal" or t["category"] not in CODES:
                raise ValueError("unresolved attribution")
            totals[int(t["block_number"])][t["category"]] += int(t["amount_wei"])
    return totals


def amounts(r, method):
    return r["v_wei"] - sum(r[k+"_wei"] for k in METHODS[method])


def economics():
    ref = flows()
    payments = grouped(source("searcher-payments"), "block_number")
    l1 = {r["tx_hash"]: r for r in source("searcher-l1-txs")}
    results = []
    for b in load_blocks():
        n = b["block_number"]
        parts = ref.pop(n, Counter())
        if sum(parts.values()) != b["ref_wei"]:
            raise ValueError(f"unreconciled Ref {n}")
        r = {k: b[k] for k in ("date_utc", "window", "slot", "slot_start_utc", "offset_s", "block_number",
                                "block_hash", "fee_recipient", "block_class", "dep_wei", "p_wei", "v_wei",
                                "fr_out_wei", "ref_wei", "pay_wei", "net_wei")}
        r["fr_role"] = "unconfirmed" if b["block_class"] == "C4" else "delivery_observed"
        r.update({k+"_wei": parts[k] for k in CODES})
        r.update({k: b[k] for k in ("br_adopted_n_pk", "br_start_n_pk", "br_adopted_gap", "br_start_gap")})
        for name in ("gross", "adjusted", "net"):
            denom = amounts(r, name)
            r[name+"_ratio"] = divided(r["pay_wei"], denom) if r["block_class"] == "C1" else None
        r["adjusted_wei"] = amounts(r, "adjusted")
        r["after_pay_ref_wei"] = r["net_wei"] - r["pay_wei"] if r["pay_wei"] is not None else None
        if r["net_wei"] != amounts(r, "net") or r["v_wei"] != r["p_wei"] + r["dep_wei"]:
            raise ValueError("unreconciled V")
        txs = payments.pop(n, [])
        for scope in ("u2", "broad", "narrow"):
            subset = [t for t in txs if (t["deposit_wei"] > 0 if scope == "u2" else
                                        l1.get(t["tx_hash"], {}).get(scope+"_l1"))]
            units = Counter()
            for t in subset:
                units[t["unit_address"]] += t["deposit_wei"]
            target = ("dep_wei", "dep_tx_count") if scope == "u2" else (scope+"_l1_dep_wei", scope+"_l1_tx")
            if (sum(units.values()), len(subset)) != tuple(b[k] for k in target):
                raise ValueError(f"payment scope {scope}")
            r[scope+"_tx"] = len(subset)
            r[scope+"_units"] = len(units)
            r[scope+"_dep_wei"] = sum(units.values())
            r[scope+"_hhi"] = concentration(list(units.values()))["hhi"]
        results.append(r)
    if payments or ref:
        raise ValueError("rows outside frozen block set")
    return results


def sensitivity(rows, method):
    c1 = [r for r in rows if r["block_class"] == "C1"]
    denom = [amounts(r, method) for r in c1]
    ratios = [divided(r["pay_wei"], d) for r, d in zip(c1, denom)]
    pay = sum(r["pay_wei"] for r in c1)
    return dict(method=method, c1=len(c1), pay_wei=pay, denominator_wei=sum(denom),
                ratio=divided(pay, sum(denom)), median_ratio=mid(ratios), negative=sum(d < 0 for d in denom),
                zero=denom.count(0), over_100=sum(v is not None and v > 1 for v in ratios),
                **{k+"_wei": sum(r[k+"_wei"] for r in c1) for k in (*CODES, "v", "ref")})


def distribution(rows):
    values = sorted(r["v_wei"] for r in rows)
    n = len(values)
    return dict(blocks=n, c1=sum(r["block_class"] == "C1" for r in rows),
                v_sum_wei=sum(values), v_min_wei=values[0], v_median_wei=mid(values), v_max_wei=values[-1],
                v_p90_wei=values[(9*n-1)//10], v_p95_wei=values[(95*n-1)//100],
                largest_block=min(r["block_number"] for r in rows if r["v_wei"] == values[-1]),
                top5_share=divided(sum(values[-5:]), sum(values)), dep_wei=sum(r["dep_wei"] for r in rows),
                p_wei=sum(r["p_wei"] for r in rows))


def associations(focus):
    for when in ("start", "adopted"):
        for x in ("n_pk", "gap"):
            key = f"br_{when}_{x}"
            observed = [r for r in focus if r[key] is not None]
            for y in ("gross_ratio", "adjusted_ratio"):
                usable = [r for r in observed if r["block_class"] == "C1" and r[y] is not None]
                yield dict(when=when, x=key, y=y, observed=len(observed), c1_pairs=len(usable),
                           spearman=spearman([r[key] for r in usable], [r[y] for r in usable]))


def group_tables(days):
    values, ratios = [], []
    for day, rows in days.items():
        for period in PERIODS:
            for shift in (SHIFTS if period == "focus" else [0]):
                sample = select(rows, period, shift)
                groups = {"ALL": sample}
                if not shift and period in ("focus", "full"):
                    groups.update(sorted(grouped(sample, "fee_recipient").items()))
                for fr, group in groups.items():
                    ctx = dict(date_utc=day, window=rows[0]["window"], period=period, shift_s=shift, fee_recipient=fr)
                    for basis, subset in (("canonical", group), ("C1", [b for b in group if b["block_class"] == "C1"])):
                        if subset:
                            values.append(dict(**ctx, population=basis, **distribution(subset)))
                    if any(r["block_class"] == "C1" for r in group):
                        for name in METHODS:
                            ratios.append(dict(**ctx, **sensitivity(group, name)))
    return values, ratios


def build():
    from src.ext_econ_report import report
    blocks = economics()
    days = split_days(blocks)
    values, ratios = group_tables(days)
    focus = select(next(iter(days.values())), "focus")
    pairs = list(associations(focus))
    tables = {"builder-economics": blocks, "payout-sensitivity": ratios, "value-distribution": values,
              "builder-correlations": pairs}
    files = {DERIVED / f"{k}.csv": csv_bytes(v) for k, v in tables.items()}
    files[REPORT / "builder-economics.md"] = report(days, ratios, pairs).encode()
    for method in METHODS:
        s = sensitivity(focus, method)
        print(method, s["c1"], "C1", s["pay_wei"]/ETH, s["denominator_wei"]/ETH, f"{float(s['ratio']):.4%}",
              "median", f"{float(s['median_ratio']):.4%}", "negative", s["negative"])
    for r in pairs:
        print(r["x"], r["y"], r["c1_pairs"], f"{r['spearman']:.6f}")
    return files


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--verify", action="store_true")
    args = cli.parse_args()
    emit(build(), args.verify)
