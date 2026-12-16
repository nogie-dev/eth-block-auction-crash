"""Reproducible address-level G3 extension tables. Read only the checked-in evidence."""
import argparse
import csv
from collections import defaultdict
from decimal import Decimal
from fractions import Fraction as F
from hashlib import sha256
from statistics import mean, median

from src.ext_evidence import ENTRY, SAFE, REPORT, emit
from src.g3_windows import DERIVED, ETH, SCOPES, csv_bytes, divided, load_blocks, select, split_days

# Byte-identical extracts from make ext-evidence-verify.
EVIDENCE = {"searcher-l1-txs": "bdc538eade8c2f4a96e08c688522c6f117ec13df8ba5489fab3789956f83a6c0",
            "searcher-safe-paths": "b87eebceb4c4cc4c2cc7e99ce6f6dc2b8bb0faf00278b212934b96bb078a94c9",
            "searcher-safe-coverage": "1c54603a159a5aa94a8c686408754b264487dae731a1c69b0fdb35fe518370c1"}
LEFT, RIGHT = "entry_contract", "fee_recipient"


def source(name):
    path = DERIVED / (name + ".csv")
    if sha256(path.read_bytes()).hexdigest() != EVIDENCE[name]:
        raise ValueError(f"unverified evidence: {name}")
    with path.open() as stream:
        return [{k: int(v) if v.lstrip("-").isdigit() else v for k, v in row.items()}
                for row in csv.DictReader(stream)]


def grouped(rows, key):
    out = defaultdict(list)
    for r in rows:
        out[r[key]].append(r)
    return out


def concentration(values):
    """HHI and uncorrected Gini. Keep active addresses with observed zero payments."""
    total, n = sum(values), len(values)
    if not total:
        return dict.fromkeys(("top1", "top3", "top5", "hhi", "gini"))
    ordered = sorted(values, reverse=True)
    return dict(top1=F(ordered[0], total), top3=F(sum(ordered[:3]), total), top5=F(sum(ordered[:5]), total),
                hhi=F(sum(x*x for x in ordered), total*total),
                gini=F(sum((n-1-2*i)*x for i, x in enumerate(ordered)), n*total))


def amount(rows):
    return sum(r["deposit_wei"] for r in rows)


def measure(rows):
    gross = amount(rows)
    return dict(l1_tx=len(rows), positive_tx=sum(t["deposit_wei"] > 0 for t in rows),
                blocks=len({t["block_number"] for t in rows}), senders=len({t["tx_from"] for t in rows}),
                deposit_wei=gross, deposit_eth=Decimal(gross)/ETH,
                entry_sent_wei=sum(t["entry_sent_wei"] for t in rows))


def partner_metrics(rows, key):
    partners = grouped(rows, key)
    payments = {k: amount(tx) for k, tx in partners.items()}
    total = sum(payments.values())
    leaders = sorted(k for k, v in payments.items() if total and v == max(payments.values()))
    weights = concentration(list(payments.values()))
    return dict(counterparties=len(partners), receiving_pairs=sum(x > 0 for x in payments.values()),
                largest_counterparties="|".join(leaders), top1_deposit_share=weights["top1"],
                top3_deposit_share=weights["top3"], hhi_deposit=weights["hhi"],
                hhi_tx=concentration([len(v) for v in partners.values()])["hhi"])


def key_strata(txs):
    # One count per transaction, even if the delivered block has several keys.
    strata = defaultdict(list)
    for t in txs:
        keys = t["delivery_pubkeys"]
        kind = "none" if not keys else "multiple" if "|" in keys else "single"
        strata[kind].append(t)
    result = {}
    for kind in ("single", "multiple", "none"):
        result[kind + "_key_tx"] = len(strata[kind])
        result[kind + "_key_wei"] = amount(strata[kind])
    return result


def aggregate(out, context, blocks, txs):
    contracts = grouped(txs, LEFT)
    fr_txs = grouped(txs, RIGHT)
    total = amount(txs)
    scope = context["definition"]
    if (total != sum(b[scope+"_l1_dep_wei"] for b in blocks) or
            len(txs) != sum(b[scope+"_l1_tx"] for b in blocks)):
        raise ValueError(f"frozen L1 mismatch: {context}")
    stats = dict(**context, canonical_blocks=len(blocks), **measure(txs), contracts=len(contracts),
                 fee_recipients=len(fr_txs))
    for metric, weights in (("deposit", [amount(g) for g in contracts.values()]),
                            ("tx", [len(g) for g in contracts.values()])):
        stats.update({f"{k}_{metric}": v for k, v in concentration(weights).items()})
    out["searcher-concentration"].append(stats)

    for entry, group in sorted(contracts.items(), key=lambda item: (-amount(item[1]), item[0])):
        left = dict(**context, entry_contract=entry, **measure(group))
        positions = [r["tx_index"] for r in group]
        edges = grouped(group, RIGHT)
        out["searcher-contract-metrics"].append(dict(
            **left, fee_recipients=len(edges), tx_share=divided(len(group), len(txs)),
            deposit_share=divided(amount(group), total), first_tx=positions.count(0),
            median_tx_index=median([F(i) for i in positions]),
            mean_position=mean(F(r["tx_index"]+1, r["block_tx_count"]) for r in group)))
        out["searcher-builder-relationships"].append(dict(**left, **partner_metrics(group, RIGHT)))
        for fr, edge in sorted(edges.items()):
            out["searcher-builder-matrix"].append(dict(
                **context, entry_contract=entry, fee_recipient=fr, **measure(edge),
                share_of_entry_tx=F(len(edge), len(group)), share_of_fr_tx=F(len(edge), len(fr_txs[fr])),
                share_of_entry_deposit=divided(amount(edge), amount(group)),
                share_of_fr_l1_deposit=divided(amount(edge), amount(fr_txs[fr])), **key_strata(edge)))

    for fr, cohort in sorted(grouped(blocks, RIGHT).items()):
        group = fr_txs[fr]
        gross = sum(r["dep_wei"] for r in cohort)
        if amount(group) != sum(r[scope+"_l1_dep_wei"] for r in cohort):
            raise ValueError(f"FR mismatch {fr}")
        out["builder-dependency"].append(dict(
            **context, fee_recipient=fr, canonical_blocks=len(cohort), fr_deposit_wei=gross,
            **measure(group), l1_share_of_fr_deposit=divided(amount(group), gross),
            **partner_metrics(group, LEFT)))


def labels(txs, safe_paths):
    roles = defaultdict(set)
    for t in txs:
        for field in (LEFT, RIGHT, "tx_from", "deposit_sources"):
            for address in t[field].split("|"):
                if address:
                    roles[address].add(field)
    for p in safe_paths:
        roles[p[RIGHT]].add(RIGHT)
        for address in p["intermediaries"].split("|"):
            if address:
                roles[address].add("intermediary")
    roles[SAFE].add("observed_destination")
    return [dict(address=a, observed_fields="|".join(sorted(v)), operator="Unknown",
                 label_status="pending_dune", attribution="unverified") for a, v in sorted(roles.items())]


def tables(txs, paths, days):
    out = defaultdict(list)
    day_txs = grouped(txs, "date_utc")
    for date, rows in days.items():
        for period in ("focus", "full"):
            blocks = select(rows, period)
            sample = select(day_txs[date], period)
            for scope in SCOPES:
                ctx = dict(date_utc=date, window=rows[0]["window"], period=period, definition=scope)
                aggregate(out, ctx, blocks, [t for t in sample if t[scope+"_l1"]])
    out["searcher-labels"] = labels(txs, paths)
    return out


def build():
    from src.ext_report import reports
    txs, paths, coverage = [source(name) for name in EVIDENCE]
    days = split_days(load_blocks())
    out = tables(txs, paths, days)
    for r in out["searcher-contract-metrics"]:
        if r["entry_contract"] == ENTRY and r["window"] == "event" and r["period"] == "focus":
            print(r["definition"], r["l1_tx"], r["blocks"], r["senders"], r["fee_recipients"],
                  r["deposit_eth"], f"{float(r['deposit_share']):.4%}")
    files = {DERIVED / (name + ".csv"): csv_bytes(rows) for name, rows in out.items()}
    market, relationship = reports(days, out, txs, paths, coverage)
    files[REPORT / "searcher-market-structure.md"] = market.encode()
    files[REPORT / "searcher-builder-relationship.md"] = relationship.encode()
    return files


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--verify", action="store_true")
    args = cli.parse_args()
    emit(build(), args.verify)
