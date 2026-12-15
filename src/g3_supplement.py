"""Rebuild minute closes and transaction-level deposit evidence from local G1 and EL files."""
import argparse
import csv
from collections import defaultdict
from datetime import timedelta
from decimal import Decimal
from fractions import Fraction as F

from src.g1_prices import RAW as BINANCE, expected_hash
from src.g2_bulk import sha256, verify
from src.g2_xatu import EXECUTION, LOG, XATU
from src.g3_execution import execute
from src.g3_flows import ALLOWLIST
from src.g3_inputs import HEAD, execution_path
from src.g3_plot_data import anchor
from src.g3_windows import DERIVED, ETH, SCOPES, csv_bytes, load_blocks, match, select, split_days
from src.select_event import SECOND, format_utc, read_bars

PROTOCOL = {"Aave V3": "Aave V3", "Aave V4": "Aave V4", "Aave V2": "Aave V2",
            "Compound III": "Compound", "Morpho": "Morpho", "Euler v2": "Euler",
            "Sky (Maker)": "Sky", "SparkLend (Aave V3 fork)": "Spark"}
NAMES = tuple(PROTOCOL.values())
SOURCE_TABLES = ("price-series", "anatomy-txs", "focus-l1-txs")
Q5_PAIR = (26559917, 26559932)
# reports/g3-block-metrics.md, frozen Q1 rules
ALLOWLIST_SHA = "99342ee41bbcf96028131561cf2fed1bd7a20380317423d5d3ebcae1ab16b2c3"


def minute_closes(bars, center, window):
    """Align the 60 bar opens with the G3 slot bins. Keep the final inclusive close."""
    first = int(center.timestamp()) * SECOND - 3600 * SECOND
    expected = first
    values = []
    for opened, closed, price in bars:
        if not first <= opened < first + 7200 * SECOND:
            continue
        if opened != expected or closed != opened + SECOND - 1 or not price.is_finite() or price <= 0:
            raise ValueError(f"invalid or missing 1s close near {format_utc(expected)}")
        expected += SECOND
        values.append(price)
        if len(values) == 60:
            end = (expected - first) // SECOND - 3600
            yield dict(date_utc=center.date().isoformat(), window=window,
                       start_utc=(center + timedelta(seconds=end-60)).strftime("%Y-%m-%dT%H:%M:%SZ"),
                       start_s=end-60, stop_s=end, close_utc=format_utc(closed),
                       seconds=len(values), min_1s_close=min(values), max_1s_close=max(values),
                       ethusdt_close=values[-1])
            values = []
    if expected != first + 7200 * SECOND:
        raise ValueError("incomplete price window")


def prices(days):
    result = []
    ledger = LOG.read_text()
    for day, rows in days.items():
        archive = BINANCE / f"ETHUSDT-1s-{day}.zip"
        digest = expected_hash(archive.with_suffix(".zip.CHECKSUM").read_bytes(), archive.name)
        if sha256(archive) != digest or not any(line.startswith(f"| {archive.name} | ") and digest in line
                                                 for line in ledger.splitlines()):
            raise ValueError(f"{day} differs from G1 checksum or ledger")
        data = list(minute_closes(read_bars([archive]), anchor(rows), rows[0]["window"]))
        a, b = (next(p["ethusdt_close"] for p in data if p["stop_s"] == s) for s in (-600, 0))
        if rows[0]["window"] == "event" and (a, b) != (Decimal("1497.68"), Decimal("1355.72")):
            raise ValueError("G1 start/end close regression")
        result.extend(data)
        print(day, "minute closes", len(data), "seconds", sum(p["seconds"] for p in data),
              "t-10m", a, "t", b, "last", data[-1]["ethusdt_close"])
    return result


def tagged(block, tx):
    result = {}
    for scope in SCOPES:
        for layer in ("l1", "l2"):
            tag = f"{scope}_{layer}"
            protocols = {PROTOCOL[name] for name in block.protocols.get((tx, tag), ())}
            if bool(protocols) != (tag in block.tags.get(tx, set())):
                raise ValueError(f"protocol and liquidation flag mismatch for {tx}")
            result[tag] = int(bool(protocols))
            result[tag + "_protocols"] = "|".join(p for p in NAMES if p in protocols)
    return result


def anatomy(role, block):
    total = block.row["dep_wei"]
    running = 0
    result = []
    ordered = sorted(block.by_tx.items(), key=lambda pair: (-pair[1], pair[0]))
    for rank, (tx, amount) in enumerate(ordered, 1):
        running += amount
        result.append(dict(role=role, block_number=block.row["block_number"], rank=rank,
                           top_10=int(rank <= 10), tx_hash=tx.decode(), deposit_wei=amount,
                           deposit_eth=Decimal(amount) / ETH, block_dep_wei=total,
                           share=F(amount, total), cumulative_wei=running,
                           cumulative_share=F(running, total), **tagged(block, tx)))
    if not total or running != total or len(result) != block.row["dep_tx_count"]:
        raise ValueError(f"{role} incomplete decomposition")
    return result


def focus_evidence(days, pair):
    if sha256(ALLOWLIST) != ALLOWLIST_SHA:
        raise ValueError("frozen allowlist changed")
    if tuple(r["block_number"] for r in pair) != Q5_PAIR:
        raise ValueError("Q5 pair mismatch")
    ranked, events = [], []
    for day, rows in days.items():
        focus = select(rows, "focus")
        for chunk in sorted({r["block_number"] // 1000 * 1000 for r in focus}):
            for table in (HEAD, *EXECUTION):
                verify(execution_path(table, chunk), f"{XATU}{table}/1000/{chunk}.parquet")
        # execute() recomputes the published fields on a copy; compare before deriving any exports.
        accounts = execute({r["slot"]: r.copy() for r in focus})
        for r in focus:
            block = accounts[r["block_number"]]
            checks = ("p_wei", "v_wei", "dep_top_wei", "dep_internal_wei", "dep_wei", "dep_tx_count",
                      "dep_sources", "ref_wei", "pay_wei", "block_class")
            checks += tuple(k for k in r if k.startswith(("broad_", "narrow_")) and k.endswith(("_tx", "_wei")))
            for key in checks:
                if r[key] != block.row[key]:
                    raise ValueError(f"{r['block_number']} frozen {key} differs")
            for tx, tags in sorted(block.tags.items()):
                if "broad_l1" in tags:
                    amount = block.by_tx[tx]
                    events.append(dict(date_utc=day, window=r["window"], block_number=r["block_number"],
                                       tx_hash=tx.decode(), deposit_wei=amount, deposit_eth=Decimal(amount) / ETH,
                                       **tagged(block, tx)))
        if rows[0]["window"] == "event":
            for label, r in zip("AB", pair):
                txs = anatomy(label, accounts[r["block_number"]])
                print(label, "hashes", len(txs), "top tx", txs[0]["tx_hash"], txs[0]["deposit_eth"],
                      f"{float(txs[0]['share']):.8%}", "top 10", f"{float(txs[9]['cumulative_share']):.8%}")
                ranked.extend(txs)
    return ranked, events


def build_sources(days, pair):
    series = prices(days)
    ranked, events = focus_evidence(days, pair)
    return dict(zip(SOURCE_TABLES, (series, ranked, events)))


def read_sources():
    # A clean checkout can regenerate the plots and derived tables without the large raw files.
    tables = {}
    for name in SOURCE_TABLES:
        with (DERIVED / f"{name}.csv").open() as stream:
            rows = list(csv.DictReader(stream))
        for row in rows:
            for key, value in row.items():
                if key in ("ethusdt_close", "min_1s_close", "max_1s_close", "deposit_eth"):
                    row[key] = Decimal(value)
                elif key in ("share", "cumulative_share"):
                    row[key] = F(value)
                elif value.lstrip("-").isdigit():
                    row[key] = int(value)
        tables[name] = rows
    return tables


def protocol_rows(events, day, window, scope):
    """Each hash contributes to one exclusive bucket and each of its observed L1 tags."""
    buckets, inclusive = defaultdict(list), defaultdict(list)
    field = scope + "_l1"
    for r in events:
        if not r[field]:
            continue
        names = r[field + "_protocols"].split("|")
        if not set(names) <= set(NAMES) or len(names) != len(set(names)):
            raise ValueError("unrecognized or repeated protocol")
        buckets[names[0] if len(names) == 1 else "multi"].append(r["deposit_wei"])
        for name in names:
            inclusive[name].append(r["deposit_wei"])
    total = sum(sum(v) for v in buckets.values())
    for name in (*NAMES, "multi"):
        values = buckets[name]
        amount = sum(values)
        yield dict(date_utc=day, window=window, definition=scope, protocol=name,
                   l1_tx=len(values), positive_tx=sum(x > 0 for x in values),
                   deposit_wei=amount, deposit_eth=Decimal(amount) / ETH,
                   share_of_l1=F(amount, total) if total else None,
                   inclusive_l1_tx=len(inclusive[name]) if name != "multi" else None,
                   inclusive_wei=sum(inclusive[name]) if name != "multi" else None)


def reconcile(days, pair, sources):
    """Check the committed extracts against the immutable block table before plotting."""
    l1 = sources["focus-l1-txs"]
    if len({r["tx_hash"] for r in l1}) != len(l1):
        raise ValueError("repeated L1 transaction")
    by_number = defaultdict(list)
    for r in l1:
        if not r["broad_l1"] or r["deposit_eth"] * ETH != r["deposit_wei"]:
            raise ValueError("invalid L1 record")
        by_number[r["block_number"]].append(r)
    totals = []
    for day, rows in days.items():
        events = []
        for block in select(rows, "focus"):
            txs = by_number.pop(block["block_number"], [])
            if any(r["date_utc"] != day for r in txs):
                raise ValueError("wrong date")
            for scope in SCOPES:
                key = scope + "_l1"
                group = [r for r in txs if r[key]]
                if (len(group) != block[key + "_tx"] or
                        sum(r["deposit_wei"] for r in group) != block[key + "_dep_wei"]):
                    raise ValueError(f"unreconciled {key} deposits at {block['block_number']}")
            events.extend(txs)
        for scope in SCOPES:
            totals.extend(protocol_rows(events, day, rows[0]["window"], scope))
    if by_number:
        raise ValueError("L1 block outside focus")
    for role, block in zip("AB", pair):
        group = [t for t in sources["anatomy-txs"] if t["role"] == role]
        if len(group) != block["dep_tx_count"] or sum(r["deposit_wei"] for r in group) != block["dep_wei"]:
            raise ValueError("anatomy transaction count or amount mismatch")
        for scope in SCOPES:
            for layer in ("l1", "l2"):
                key = scope + "_" + layer
                if sum(t["deposit_wei"] for t in group if t[key]) != block[key + "_dep_wei"]:
                    raise ValueError(f"anatomy {key} mismatch")
    return totals


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    days = split_days(load_blocks())
    pair, _ = match(select(next(iter(days.values())), "focus"))
    sources = build_sources(days, pair)
    reconcile(days, pair, sources)
    for name, rows in sources.items():
        path = DERIVED / f"{name}.csv"
        data = csv_bytes(rows)
        if args.verify:
            if path.read_bytes() != data:
                raise ValueError(f"reproduction mismatch for {name}")
        else:
            path.write_bytes(data)
        print("verified" if args.verify else "generated", path.name, len(rows), sha256(path))
