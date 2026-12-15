"""Join Xatu EL partitions with canonical payloads and validate historic receipts."""
from collections import Counter, defaultdict

from src.g2_bid_qa import wei
from src.g2_xatu import EXECUTION
from src.g3_flows import Accounting, Transfer, TRANSFER, effective_price, reverted, rules
from src.g3_inputs import HEAD, HISTORIC, execution_path, receipts

BASE = ("block_number", "transaction_index", "transaction_hash")
TX = BASE + ("from_address", "to_address", "value", "success", "gas_used", "gas_price",
             "transaction_type", "max_fee_per_gas", "max_priority_fee_per_gas")
TRACE = BASE + ("trace_address", "action_type", "action_call_type", "action_from", "action_to",
                "result_address", "action_value", "error", "subtraces")
LOGS = BASE + ("log_index", "address", "topic0", "topic1", "topic2", "topic3", "data")


def batches(table, chunk, targets, fields):
    import pyarrow as pa
    import pyarrow.compute as pc
    import pyarrow.parquet as pq
    file = pq.ParquetFile(execution_path(table, chunk))
    numbers = pa.array(list(targets), type=pa.uint64())
    for batch in file.iter_batches(batch_size=65536, columns=[*fields, "meta_network_name"]):
        part = batch.filter(pc.is_in(batch.column("block_number"), value_set=numbers))
        if not part.num_rows:
            continue
        if pc.unique(part.column("meta_network_name")).to_pylist() != [b"mainnet"]:
            raise ValueError(f"{chunk} wrong network")
        yield part.select(list(fields))


def records(batch):
    return zip(*(col.to_pylist() for col in batch.columns))


def headers(chunk, targets):
    seen = set()
    fields = ("block_number", "block_hash", "author", "base_fee_per_gas", "gas_used")
    for batch in batches(HEAD, chunk, targets, fields):
        for n, h, fr, base, gas in records(batch):
            row = targets[n].row
            if (n in seen or row["block_hash"] != h.decode() or targets[n].fr != fr.lower()
                    or row["base_fee_per_gas_wei"] != base or row["gas_used"] != gas):
                raise ValueError(f"conflicting canonical execution block {n}")
            seen.add(n)
    if seen != targets.keys():
        raise ValueError(f"{chunk} missing execution headers")


def transactions(chunk, targets, historic):
    txs = {}
    ids = {n: set() for n in targets}
    for batch in batches(EXECUTION[0], chunk, targets, TX):
        for n, i, h, src, dst, raw, success, gas, price, kind, cap, tip in records(batch):
            block = targets[n]
            base = block.row["base_fee_per_gas_wei"]
            price = effective_price(price, kind, cap, tip, base)
            block.priority += gas * (price - base)
            block.gas += gas
            if h in txs or i in ids[n] or success is None:
                raise ValueError(f"duplicate or incomplete tx {n} {i}")
            ids[n].add(i)
            src, dst, amount = src.lower(), (dst or b"").lower(), wei(raw)
            txs[h] = (n, i, src, dst, amount, success)
            if historic:
                r = historic[h]
                if (int(r["blockNumber"], 16), r["blockHash"], int(r["transactionIndex"], 16),
                    int(r["gasUsed"], 16), int(r["effectiveGasPrice"], 16), int(r["status"], 16)) != (
                        n, block.row["block_hash"], i, gas, price, success):
                    raise ValueError(f"receipt mismatch {h}")
            if success and (src == block.fr or (dst and dst in (block.fr, block.proposer))):
                block.transfers.append(Transfer(h, (), src, dst, amount))
    for n, indexes in ids.items():
        if indexes != set(range(targets[n].row["tx_count"])):
            raise ValueError(f"{n}: incomplete transaction indexes")
    if historic and historic.keys() != txs.keys():
        raise ValueError("missing historic transactions")
    return txs


def normalized(column):
    import pyarrow.compute as pc
    return pc.ascii_lower(column.cast("string")).cast("binary")


def traces(chunk, targets, txs, qa):
    import pyarrow as pa
    import pyarrow.compute as pc
    from_fr = pa.array(sorted({b.fr for b in targets.values()}))
    destinations = pa.array(sorted({a for b in targets.values() for a in (b.fr, b.proposer) if a}))
    roots, failed, relevant = set(), defaultdict(set), []
    n_children = n_traces = 0
    for batch in batches(EXECUTION[1], chunk, targets, TRACE):
        n_traces += batch.num_rows
        n_children += pc.sum(batch.column("subtraces")).as_py()
        # Keep every root and failed path, even if its own addresses are unrelated to FR.
        keep = pc.or_(pc.is_null(batch.column("trace_address")), pc.is_valid(batch.column("error")))
        for field, addresses in (("action_from", from_fr), ("action_to", destinations),
                                 ("result_address", destinations)):
            keep = pc.or_(keep, pc.is_in(normalized(batch.column(field)), value_set=addresses))
        decimal_values = pa.types.is_binary(batch.column("action_value").type)
        for n, i, h, path, kind, call, src, dst, contract, raw, error, _ in records(batch.filter(keep)):
            num, idx, sender, to, value, ok = txs[h]
            if (num, idx) != (n, i):
                raise ValueError(f"trace transaction mismatch {h}")
            amount = int(raw) if decimal_values else wei(raw)
            src = (src or b"").lower()
            dst = ((contract if kind == b"create" else dst) or b"").lower()
            block = targets[n]
            if path is None:
                if (h in roots or sender != src or value != amount or (to and to != dst)
                        or ok == bool(error)):
                    raise ValueError(f"bad root trace at {n} {i}: {(sender, to, value, ok, src, dst, amount, error)}")
                roots.add(h)
                if ok and not to and dst and dst in (block.fr, block.proposer) and src != block.fr:
                    block.transfers.append(Transfer(h, (), src, dst, amount))
                continue
            if not ok:
                continue
            parts = tuple(path.split(b"_"))
            if error:
                failed[h].add(parts)
                continue
            if kind == b"call" and call != b"call":
                continue
            if kind not in (b"call", b"create", b"suicide"):
                raise ValueError(f"unknown trace type {kind}")
            if src == block.fr or (amount and dst and dst in (block.fr, block.proposer)):
                relevant.append((n, Transfer(h, parts, src, dst, amount)))
    if roots != txs.keys() or n_children + len(roots) != n_traces:
        raise ValueError(f"trace coverage {chunk}: {len(roots)}/{len(txs)}, {n_children} + roots vs {n_traces}")
    seen = set()
    for n, t in relevant:
        if (t.tx, t.path) in seen:
            raise ValueError(f"duplicate transfer path {t}")
        seen.add((t.tx, t.path))
        if reverted(t.path, failed.get(t.tx, set())):
            qa["excluded_descendants"] += 1
        else:
            targets[n].transfers.append(t)
    qa.update(tx=len(txs), roots=len(roots), traces=n_traces)


def validate_log(txs, n, i, h):
    tx = txs[h]
    if (n, i) != tx[:2] or not tx[-1]:
        raise ValueError(f"unmatched or unsuccessful tx log {h}")


def logs(chunk, targets, txs, historic, mapping, qa):
    if historic:
        seen = defaultdict(set)
        for h, receipt in historic.items():
            n, i = txs[h][:2]
            for log in receipt["logs"]:
                validate_log(txs, n, i, h)
                if (log.get("removed") or log["blockHash"] != targets[n].row["block_hash"]
                        or log["transactionHash"].encode() != h or int(log["transactionIndex"], 16) != i
                        or int(log["blockNumber"], 16) != n):
                    raise ValueError("historic receipt log mismatch")
                index = int(log["logIndex"], 16)
                if index in seen[n]:
                    raise ValueError("duplicate historic log index")
                seen[n].add(index)
                topics = [t.encode() for t in log["topics"]]
                targets[n].log(mapping, h, log["address"].encode(), *(topics + [None] * (4 - len(topics))),
                               log["data"].encode())
        for n, idx in seen.items():
            if idx != set(range(len(idx))):
                raise ValueError(f"log index gap {n}")
            qa["logs"] += len(idx)
        return

    import pyarrow as pa
    import pyarrow.compute as pc
    topics = pa.array(sorted({topic for _, topic in mapping}))
    recipients = pa.array(sorted({b"0x" + b"0" * 24 + b.fr[2:] for b in targets.values()}))
    indexes = defaultdict(set)
    for batch in batches(EXECUTION[2], chunk, targets, LOGS):
        qa["logs"] += batch.num_rows
        for n, index in zip(batch.column("block_number").to_pylist(), batch.column("log_index").to_pylist()):
            if index in indexes[n]:
                raise ValueError(f"duplicate log index {n} {index}")
            indexes[n].add(index)
        topic0 = normalized(batch.column("topic0"))
        tokens = pc.and_(pc.equal(topic0, TRANSFER),
                         pc.is_in(normalized(batch.column("topic2")), value_set=recipients))
        relevant = pc.or_(pc.is_in(topic0, value_set=topics), tokens)
        for n, i, h, _, address, t0, t1, t2, t3, data in records(batch.filter(relevant)):
            validate_log(txs, n, i, h)
            targets[n].log(mapping, h, address, t0, t1, t2, t3, data)
    qa["no_log_blocks"] += len(targets) - len(indexes)
    for n, idx in indexes.items():
        if idx != set(range(len(idx))):
            raise ValueError(f"log index gap {n}")


def execute(rows):
    mapping, qa = rules(), Counter()
    chunks = defaultdict(dict)
    for row in rows.values():
        n = row["block_number"]
        chunks[n - n % 1000][n] = Accounting(row)
    for chunk, targets in chunks.items():
        headers(chunk, targets)
        historic = {r["transactionHash"].encode(): r for n in targets if n in HISTORIC.values()
                    for r in receipts(n)}
        txs = transactions(chunk, targets, historic)
        traces(chunk, targets, txs, qa)
        logs(chunk, targets, txs, historic, mapping, qa)
        for block in targets.values():
            block.finish()
        del txs
    print(next(iter(rows.values()))["date_utc"], "EL", dict(qa), flush=True)
    return {n: b for targets in chunks.values() for n, b in targets.items()}
