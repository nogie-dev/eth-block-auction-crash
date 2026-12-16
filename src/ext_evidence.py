"""G3 extension. Read local Xatu partitions only. No credentials or remote data."""
import argparse
import csv
from collections import Counter, defaultdict
from decimal import Decimal
from hashlib import sha256

from src.g2_bid_qa import PRIOR, wei
from src.g2_bulk import FIXTURE, REFERENCE, verify
from src.g2_coverage import BLOCK, EP, canonical, seconds
from src.g2_xatu import BEACON, DAILY, DAYS, DELIVERED, EVENT, EXECUTION, RAW, XATU, partition
from src.g3_chain import metadata, window
from src.g3_execution import (BASE, TRACE, Accounting, batches, headers, logs, normalized, records,
                              traces, transactions)
from src.g3_flows import ALLOWLIST, effective_price, reverted, rules
from src.g3_inputs import HEAD, execution_path
from src.g3_supplement import ALLOWLIST_SHA, tagged
from src.g3_windows import DERIVED, ETH, ROOT, csv_bytes, load_blocks, select, split_days

ENTRY = "0x22330d953ae5b6e67cb0251cb55fdaa0f6b00005"
SAFE = "0x149b41b1e4c00b5f9aa34b14fd9f84cfd2f014e5"
TARGETS = (26559865, 26559872, 26559877, 26559891, 26559897, 26559902)
REPORT = ROOT / "reports"


def emit(files, check):
    for path, body in files.items():
        if check:
            if path.read_bytes() != body:
                raise ValueError(f"not reproducible: {path}")
        else:
            path.write_bytes(body)
        print("verified" if check else "generated", path.name, body.count(b"\n") - 1 if path.suffix == ".csv"
              else f"{len(body)} B", sha256(body).hexdigest())


def verify_day(day, chunks):
    for table in (BEACON, DELIVERED):
        url = partition(table, day)
        path = (FIXTURE if table == DELIVERED else RAW / table / f"{day}.parquet") if day == REFERENCE else DAILY[url]
        verify(path, url)
    for chunk in chunks:
        for table in (HEAD, *EXECUTION):
            if day == REFERENCE and table == EXECUTION[2]:
                continue
            verify(execution_path(table, chunk), f"{XATU}{table}/1000/{chunk}.parquet")


def scan_safe(chunk, numbers):
    """Locate relevant transaction hashes before reading their entire call trees."""
    import pyarrow.compute as pc
    hits = defaultdict(set)
    for batch in batches(EXECUTION[1], chunk, numbers, BASE + ("action_to", "result_address")):
        for key in ("action_to", "result_address"):
            keep = pc.equal(normalized(batch.column(key)), SAFE.encode())
            for n, h in zip(batch.column("block_number").filter(keep).to_pylist(),
                            batch.column("transaction_hash").filter(keep).to_pylist()):
                hits[n].add(h)
    return hits


def safe_tree(tree, ok, src, dst, value):
    """Check root and each funded path. Never sum parent transfers with their children."""
    if not ok:
        return []
    failed = {p for p, t in tree.items() if t[4]}
    if tree[()][:3] != (src, dst, value) or () in failed:
        raise ValueError("inconsistent root")
    valid = {}
    sums = Counter()
    for path, (a, b, amount, kind, _, call) in tree.items():
        if not amount or reverted(path, failed):
            continue
        if kind == b"call" and call != b"call":
            continue
        if kind not in (b"call", b"create", b"suicide"):
            raise ValueError("unknown ETH movement")
        valid[path] = (a, b, amount, kind)
        if path:
            sums[path[:-1]] += amount
    result = []
    for path, (a, b, amount, kind) in sorted(valid.items()):
        if b != SAFE.encode() or a == b:
            continue
        # Only report value paths fully funded by the root. Reject any ambiguous branch.
        intermediaries = []
        for depth in range(len(path)):
            parent = path[:depth]
            if parent not in valid or path[:depth+1] not in valid:
                raise ValueError("unfunded ancestor")
            _, to, sent, _ = valid[parent]
            if to != valid[path[:depth+1]][0] or to == SAFE.encode() or sums[parent] > sent:
                raise ValueError("unresolved Safe funding path")
            intermediaries.append(to.decode())
        result.append(dict(trace_path=b"_".join(path).decode() or "root", trace_kind=kind.decode(),
                           intermediaries="|".join(intermediaries), terminal_from=a.decode(),
                           destination=b.decode(), received_wei=amount, received_eth=Decimal(amount)/ETH))
    if sum(r["received_wei"] for r in result) > value:
        raise ValueError("terminal receipts exceed root")
    return result


def safe_paths(chunk, hits, accounts, txs):
    import pyarrow as pa
    import pyarrow.compute as pc
    if not hits:
        return []
    trees = defaultdict(dict)
    wanted = set().union(*hits.values())
    for batch in batches(EXECUTION[1], chunk, hits, TRACE):
        col = batch.column("transaction_hash")
        keep = pc.is_in(col, value_set=pa.array(sorted(wanted), type=col.type))
        binary = pa.types.is_binary(batch.column("action_value").type)
        for n, i, h, path, kind, call, a, b, contract, raw, err, _ in records(batch.filter(keep)):
            key = tuple(path.split(b"_")) if path is not None else ()
            if (n, i) != txs[h][:2] or key in trees[h]:
                raise ValueError("duplicate path or invalid transaction")
            target = contract if kind == b"create" else b
            trees[h][key] = (a.lower(), (target or b"").lower(), int(raw) if binary else wei(raw), kind, err, call)
    if trees.keys() != wanted:
        raise ValueError("incomplete set of Safe traces")
    result = []
    for h in sorted(wanted, key=lambda h: txs[h][:2]):
        n, i, sender, to, amount, ok = txs[h]
        r = accounts[n].row
        for t in safe_tree(trees[h], ok, sender, to, amount):
            if sender.decode() != r["fee_recipient"] or h.decode() == r["pay_tx"] or to == sender:
                raise ValueError("Safe transfer not a distinct FR outflow")
            result.append(dict(date_utc=r["date_utc"], block_number=n, block_hash=r["block_hash"],
                               block_class=r["block_class"], tx_index=i, tx_hash=h.decode(),
                               fee_recipient=sender.decode(), root_to=to.decode(), root_wei=amount, **t))
    return result


def evidence(block, txs):
    r = block.row
    senders = defaultdict(Counter)
    for t in block.transfers:
        if t.amount and t.dst == block.fr and t.src != block.fr:
            senders[t.tx][t.src] += t.amount
    for h in sorted(block.tags, key=lambda h: txs[h][1]):
        if "broad_l1" not in block.tags[h]:
            continue
        n, index, sender, to, _, ok = txs[h]
        amount = block.by_tx[h]
        if not ok or n != r["block_number"] or sum(senders[h].values()) != amount:
            raise ValueError(f"invalid L1 evidence: {h}")
        yield dict(date_utc=r["date_utc"], window=r["window"], slot=r["slot"], offset_s=r["offset_s"],
                   block_number=n, block_hash=r["block_hash"], block_class=r["block_class"],
                   tx_hash=h.decode(), tx_index=index, block_tx_count=r["tx_count"],
                   tx_from=sender.decode(), entry_contract=to.decode() or "Unknown",
                   fee_recipient=r["fee_recipient"], delivery_pubkeys=r["delivery_pubkeys"] or "",
                   deposit_wei=amount, deposit_eth=Decimal(amount)/ETH, entry_sent_wei=senders[h][to],
                   deposit_sources="|".join(sorted(a.decode() for a in senders[h])), **tagged(block, h))


def payment_evidence(chunk, accounts, txs, payments, extras):
    """U1 union U2. Recheck all priority fees against U3 before exporting the subset."""
    protocols = {a for a, _ in rules()}
    for batch in batches(HEAD, chunk, accounts, ("block_number", "extra_data")):
        for n, extra in records(batch):
            extras.append(dict(block_number=n, extra_data=extra.decode() if extra else ""))
    wanted = {h for b in accounts.values() for h in b.by_tx}
    wanted.update(h for b in accounts.values() for h, tags in b.tags.items() if "broad_l1" in tags)
    created = {h for h in wanted if not txs[h][3]}
    addresses = {}
    if created:
        import pyarrow.compute as pc
        fields = ("block_number", "transaction_hash", "trace_address", "result_address")
        for batch in batches(EXECUTION[1], chunk, accounts, fields):
            for _, h, _, addr in records(batch.filter(pc.is_null(batch.column("trace_address")))):
                if h in created:
                    addresses[h] = addr.lower()
    total = Counter()
    fields = BASE + ("gas_used", "gas_price", "transaction_type", "max_fee_per_gas", "max_priority_fee_per_gas")
    for batch in batches(EXECUTION[0], chunk, accounts, fields):
        for n, idx, h, gas, price, typ, cap, tip in records(batch):
            block = accounts[n]
            base = block.row["base_fee_per_gas_wei"]
            p = gas * (effective_price(price, typ, cap, tip, base) - base)
            total[n] += p
            if h not in wanted:
                continue
            sender, to = txs[h][2:4]
            if to in protocols:
                unit, kind = sender, "direct"
            elif to:
                unit, kind = to, "contract"
            else:
                unit, kind = addresses[h], "create"
            payments.append(dict(block_number=n, tx_index=idx, tx_hash=h.decode(), unit_type=kind,
                                 unit_address=unit.decode(), deposit_wei=block.by_tx[h], p_wei=p))
            wanted.remove(h)
    if wanted or any(total[n] != b.row["p_wei"] for n, b in accounts.items()):
        raise ValueError("missing transaction or inconsistent priority fee")


def execute_chunk(chunk, rows, hits, frozen=None, supplements=None):
    accounts = {r["block_number"]: Accounting(r) for r in rows}
    headers(chunk, accounts)
    txs = transactions(chunk, accounts, {})
    qa = Counter()
    traces(chunk, accounts, txs, qa)
    if frozen is not None:
        logs(chunk, accounts, txs, {}, rules(), qa)
    entries = []
    for block in accounts.values():
        r = block.finish()
        if frozen is not None:
            original = frozen[r["block_number"]]
            for k, v in r.items():
                if k.endswith(("_share", "_ratio")) or k == "token_in_raw":
                    continue
                if original[k] != (None if v == "" else v):
                    raise ValueError(f"frozen mismatch {r['block_number']} {k}")
            entries.extend(evidence(block, txs))
    paths = safe_paths(chunk, hits, accounts, txs)
    if supplements is not None:
        payment_evidence(chunk, accounts, txs, *supplements)
    print(chunk, "blocks", len(rows), "L1", len(entries), "Safe paths", len(paths), dict(qa), flush=True)
    return entries, paths


def historic():
    """The archive covers only part of the old cohort. Classify only candidate receipt blocks."""
    import pyarrow.parquet as pq
    with (PRIOR / "cohort100.csv").open() as stream:
        numbers = {int(r["block"]) for r in csv.DictReader(stream)}
    with (PRIOR / "blocks.csv").open() as stream:
        prior = {int(r["block"]): (int(r["slot"]), r["hash"]) for r in csv.DictReader(stream)
                 if int(r["block"]) in numbers}
    grid = range(min(s for s, _ in prior.values()), max(s for s, _ in prior.values())+1)
    available = {n for n in numbers if all(execution_path(t, n-n%1000).exists() for t in (HEAD, *EXECUTION[:2]))}
    chunk, = {n-n%1000 for n in available}
    verify_day(REFERENCE, {chunk})
    data = pq.ParquetFile(RAW / BEACON / f"{REFERENCE}.parquet").read(columns=list(BLOCK)).to_pylist()
    for r in data:
        r.setdefault("payload_present", None)
        if r["meta_network_name"] != b"mainnet" or r["slot_start_date_time"] != seconds(r["slot"]):
            raise ValueError("reference slot or network")
    blocks, _ = canonical(grid, data)
    if {b[EP+"block_number"]: (s, b[EP+"block_hash"].decode()) for s, b in blocks.items()} != prior:
        raise ValueError("historic identities")
    # Only the earlier EL partition exists. Validate tx and trace coverage for all its cohort blocks.
    import pyarrow.compute as pc
    hashes = {}
    for batch in batches(HEAD, chunk, available, ("block_number", "block_hash")):
        for n, h in records(batch):
            if n in hashes or prior[n][1] != h.decode():
                raise ValueError("historical block hash")
            hashes[n] = h
    txs, roots, children, count = set(), set(), 0, 0
    for batch in batches(EXECUTION[0], chunk, available, BASE):
        txs.update(records(batch))
    for batch in batches(EXECUTION[1], chunk, available, BASE + ("trace_address", "subtraces")):
        count += batch.num_rows
        children += pc.sum(batch.column("subtraces")).as_py()
        roots.update(records(batch.filter(pc.is_null(batch.column("trace_address"))).select(list(BASE))))
    expected = {n: blocks[prior[n][0]][EP+"transactions_count"] for n in available}
    if (set(hashes) != available or Counter(n for n, _, _ in txs) != expected
            or roots != txs or count != children + len(txs)):
        raise ValueError("incomplete historical block or transaction coverage")
    hits = scan_safe(chunk, available)
    matched = {prior[n][0]: blocks[prior[n][0]] for n in sorted(hits)}
    rows = metadata(REFERENCE, grid, matched)
    _, paths = execute_chunk(chunk, list(rows.values()), hits)
    print("prior", len(available), "of", len(numbers), "missing", min(numbers-available), max(numbers-available))
    return prior, available, rows, paths


def safe_coverage(day, prior, available, indexed, paths):
    by_block = defaultdict(list)
    for t in paths:
        by_block[t["block_number"]].append(t)
    for n, (slot, block_hash) in sorted(prior.items()):
        known = n in available
        r = indexed.get(slot, {})
        subset = by_block[n]
        amount = sum(p["received_wei"] for p in subset)
        roots = {p["tx_hash"]: p["root_wei"] for p in subset}
        if subset and (not known or sum(roots.values()) > r["ref_wei"]):
            raise ValueError(f"Safe root sum exceeds FR residual {n}")
        yield dict(date_utc=str(day), block_number=n, slot=slot, block_hash=block_hash,
                   el_covered=int(known), block_class=r.get("block_class"), ref_wei=r.get("ref_wei"),
                   received_wei=amount if known else None, tx_count=len(roots) if known else None,
                   path_count=len(subset) if known else None)


def build():
    if sha256(ALLOWLIST.read_bytes()).hexdigest() != ALLOWLIST_SHA:
        raise ValueError("frozen Q1 list changed")
    days = split_days(load_blocks())
    prior, available, reference, historic_paths = historic()
    coverage = list(safe_coverage(REFERENCE, prior, available, reference, historic_paths))
    entries, paths, payments, extras = [], [], [], []
    for day in (EVENT, *DAYS[:-1]):
        day_rows = days[str(day)]
        frozen = {r["block_number"]: r for r in day_rows}
        chunks = {n-n%1000 for n in frozen}
        verify_day(day, chunks)
        grid, blocks = window(day)
        rows = metadata(day, grid, blocks)
        if set(frozen) != {r["block_number"] for r in rows.values()}:
            raise ValueError("incomplete canonical set")
        focus = {r["block_number"]: (r["slot"], r["block_hash"]) for r in select(day_rows, "focus")}
        for chunk in sorted(chunks):
            part = [r for r in rows.values() if chunk <= r["block_number"] < chunk+1000]
            nums = [n for n in focus if chunk <= n < chunk+1000]
            hits = scan_safe(chunk, nums) if day == EVENT and nums else {}
            txs, observed = execute_chunk(chunk, part, hits, frozen, (payments, extras))
            entries.extend(txs)
            paths.extend(observed)
        if day == EVENT:
            coverage.extend(safe_coverage(day, focus, set(focus), rows, paths))
    all_l1 = {r["tx_hash"]: r for r in entries}
    with (DERIVED / "focus-l1-txs.csv").open() as stream:
        old = {r["tx_hash"]: r for r in csv.DictReader(stream)}
    if len(all_l1) != len(entries) or set(old) != {h for h, r in all_l1.items() if -600 <= r["offset_s"] < 600}:
        raise ValueError("transaction set differs from G3")
    for h, r in old.items():
        if any(str(all_l1[h][k]) != v for k, v in r.items()):
            raise ValueError(f"G3 receipt or tag mismatch at {h}")
    results = {"searcher-l1-txs": entries, "searcher-safe-paths": historic_paths+paths,
               "searcher-safe-coverage": coverage,
               "searcher-payments": sorted(payments, key=lambda p: (p["block_number"], p["tx_index"])),
               "searcher-block-extra": sorted(extras, key=lambda p: p["block_number"])}
    for name, records_out in results.items():
        print(name, len(records_out))
    return {DERIVED / f"{k}.csv": csv_bytes(v) for k, v in results.items()}


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--verify", action="store_true")
    args = cli.parse_args()
    emit(build(), args.verify)
