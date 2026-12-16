"""Classify the frozen Ref by same-block addresses and funded ETH paths. Offline only."""
import argparse
from collections import Counter, defaultdict
from datetime import date

from src.ext_evidence import SAFE, emit, verify_day
from src.ext_market import source
from src.g2_bid_qa import wei
from src.g2_xatu import EXECUTION
from src.g3_execution import Accounting, TRACE, batches, headers, records, traces, transactions
from src.g3_flows import reverted
from src.g3_windows import DERIVED, ETH, csv_bytes, load_blocks, split_days

# Full published address in reports/literature-review.md, L8. Destination match only.
REFUND = "0x62a29205f7ff00f4233d9779c210150787638e7f"
CODES = ("r1", "r2", "r3", "r4", "r5")


def read_trees(chunk, targets, ids, txs):
    import pyarrow as pa
    import pyarrow.compute as pc
    trees = defaultdict(dict)
    if not ids:
        return trees
    for batch in batches(EXECUTION[1], chunk, targets, TRACE):
        col = batch.column("transaction_hash")
        part = batch.filter(pc.is_in(col, value_set=pa.array(sorted(ids), type=col.type)))
        binary = pa.types.is_binary(batch.column("action_value").type)
        for n, idx, h, path, kind, call, a, b, contract, raw, err, _ in records(part):
            key = tuple(path.split(b"_")) if path is not None else ()
            if (n, idx) != txs[h][:2] or key in trees[h]:
                raise ValueError("duplicate outflow or invalid tx")
            target = contract if kind == b"create" else b
            trees[h][key] = (a.lower(), (target or b"").lower(), int(raw) if binary else wei(raw), kind, err, call)
    if set(trees) != ids:
        raise ValueError("missing FR tree")
    return trees


def classify(destination, payers, proposer):
    choices = []
    if destination in payers:
        choices.append("r1")
    if destination == REFUND:
        choices.append("r2")
    if destination == SAFE:
        choices.append("r3")
    if destination == proposer:
        choices.append("r4")
    if len(choices) > 1:
        raise ValueError(f"overlapping outflow definitions {destination} {choices}")
    return choices[0] if choices else "r5"


def allocate(tree, payers, proposer, payment):
    """Walk a successful FR transaction. Only forward an exact, conserved ETH split."""
    failed = {p for p, t in tree.items() if t[4]}
    children = defaultdict(list)
    for path, (a, b, value, kind, _, call) in tree.items():
        if not path or not value or reverted(path, failed):
            continue
        if kind == b"call" and call != b"call":
            continue
        if kind not in (b"call", b"create", b"suicide"):
            raise ValueError(f"unknown outflow {kind}")
        children[path[:-1]].append(path)

    def visit(path):
        a, b, value, kind, _, _ = tree[path]
        dst = b.decode()
        legs = children[path]
        method = "terminal"
        if payment and dst == proposer and value == payment:
            yield path, "pay", value, "matched"
            return
        if legs:
            if all(tree[k][0] == b for k in legs) and sum(tree[k][2] for k in legs) == value:
                for k in sorted(legs):
                    yield from visit(k)
                return
            method = "unresolved_split"
        yield path, classify(dst, payers, proposer), value, method

    if () in failed or not tree[()][2]:
        raise ValueError("invalid FR root")
    legs = list(visit(()))
    if (sum(v for _, _, v, _ in legs) != tree[()][2] or
            sum(v for _, cat, v, _ in legs if cat == "pay") != payment):
        raise ValueError("unreconciled Ref or Pay")
    return legs


def addresses(block, txs, units):
    roles = defaultdict(set)
    for t in block.transfers:
        if t.dst != block.fr or t.src == block.fr or not t.amount:
            continue
        sender, to = txs[t.tx][2:4]
        roles[sender.decode()].add("sender")
        roles[to.decode() if to else units[t.tx]].add("entry")
        roles[t.src.decode()].add("payer")
    return roles


def extract(chunk, rows, units):
    frozen = {r["block_number"]: r for r in rows}
    targets = {n: Accounting(r.copy()) for n, r in frozen.items()}
    headers(chunk, targets)
    txs = transactions(chunk, targets, {})
    traces(chunk, targets, txs, Counter())
    out = {}
    for n, block in targets.items():
        r = block.finish()
        for field in ("block_class", "dep_wei", "p_wei", "pay_wei", "pay_tx", "ref_wei", "fr_out_wei"):
            if r[field] != frozen[n][field]:
                raise ValueError(f"{n} mismatch {field}")
        for t in block.transfers:
            if t.src == block.fr and t.dst != block.fr and t.amount:
                if t.path or t.tx in out:
                    raise ValueError(f"FR internal leg requires separate attribution at {n}")
                out[t.tx] = t
    trees = read_trees(chunk, targets, set(out), txs)
    results, totals = [], Counter()
    roles = {n: addresses(b, txs, units) for n, b in targets.items()}
    for h, t in sorted(out.items(), key=lambda pair: txs[pair[0]][:2]):
        n, index = txs[h][:2]
        r = frozen[n]
        tree = trees[h]
        if tree[()][:3] != (t.src, t.dst, t.amount):
            raise ValueError("root mismatch")
        payment = r["pay_wei"] if h.decode() == r["pay_tx"] else 0
        for path, code, v, method in allocate(tree, roles[n], r["proposer_fee_recipient"], payment):
            if code == "pay":
                continue
            src, dst, _, kind, _, _ = tree[path]
            totals[n] += v
            results.append(dict(date_utc=r["date_utc"], block_number=n, block_class=r["block_class"],
                                fee_recipient=r["fee_recipient"], tx_index=index, tx_hash=h.decode(),
                                root_to=t.dst.decode(), root_wei=t.amount,
                                trace_path=b"_".join(path).decode() or "root", trace_kind=kind.decode(),
                                terminal_from=src.decode(), destination=dst.decode(),
                                matched_roles="|".join(sorted(roles[n].get(dst.decode(), ()))),
                                method=method, category=code, amount_wei=v))
    if any(totals[n] != r["ref_wei"] for n, r in frozen.items()):
        raise ValueError("Ref differs from G3")
    print(chunk, "blocks", len(rows), "Ref paths", len(results), Counter(t["method"] for t in results),
          "categories", Counter(t["category"] for t in results), flush=True)
    return results


def build():
    units = {r["tx_hash"].encode(): r["unit_address"] for r in source("searcher-payments")}
    out = []
    for day, blocks in split_days(load_blocks()).items():
        chunks = sorted({r["block_number"]//1000*1000 for r in blocks})
        verify_day(date.fromisoformat(day), chunks)
        for chunk in chunks:
            out.extend(extract(chunk, [r for r in blocks if r["block_number"]//1000*1000 == chunk], units))
    focus = {b["block_number"] for b in load_blocks() if b["window"] == "event" and -600 <= b["offset_s"] < 600}
    expected = {(p["tx_hash"], str(p["trace_path"]), p["received_wei"]) for p in source("searcher-safe-paths")
                if p["block_number"] in focus}
    found = {(p["tx_hash"], p["trace_path"], p["amount_wei"]) for p in out
             if p["block_number"] in focus and p["category"] == "r3"}
    if found != expected:
        raise ValueError("Safe paths differ from earlier evidence")
    for code in CODES:
        matches = [p for p in out if p["category"] == code and p["block_number"] in focus and p["block_class"] == "C1"]
        print(code, len(matches), sum(p["amount_wei"] for p in matches)/ETH)
    return {DERIVED/"builder-outflows.csv": csv_bytes(out)}


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--verify", action="store_true")
    args = cli.parse_args()
    emit(build(), args.verify)
