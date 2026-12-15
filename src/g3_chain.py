"""One canonical slot set per window. Keep all relay labels only for delivery checks."""
import csv
from collections import defaultdict
from datetime import datetime, timezone
from decimal import Decimal

from src.g2_bid_qa import PRIOR, wei
from src.g2_bulk import FIXTURE, REFERENCE
from src.g2_coverage import BLOCK, DELIVERY, EP, canonical, read, seconds, slots, text
from src.g2_xatu import ANCHOR, BEACON, DAILY, DELIVERED, EVENT, RAW, partition
from src.g3_inputs import HISTORIC


def ratio(numerator, denominator):
    if not denominator or numerator is None:
        return None
    return format(Decimal(numerator) / Decimal(denominator), ".18f")


def window(day):
    if day != REFERENCE:
        grid = slots(day)
        blocks, _ = canonical(grid, read(day, BEACON))
        with (RAW / "slots-all.csv").open() as stream:
            frozen = {int(r["slot"]): r["block_hash"] for r in csv.DictReader(stream)
                      if r["date"] == str(day)}
        if frozen != {s: text(blocks.get(s, {}).get(EP + "block_hash", b"")) for s in grid}:
            raise ValueError(f"{day}: inconsistent with G2 grid")
        return grid, blocks

    import pyarrow.parquet as pq
    grid = range(min(HISTORIC), max(HISTORIC) + 1)
    records = pq.ParquetFile(RAW / BEACON / f"{day}.parquet").read(columns=list(BLOCK)).to_pylist()
    for row in records:
        row.setdefault("payload_present", None)  # Older schema. Check all payload fields below.
        if row["meta_network_name"] != b"mainnet" or row["slot_start_date_time"] != seconds(row["slot"]):
            raise ValueError("invalid historic slot")
    blocks, _ = canonical(grid, records)
    with (PRIOR / "blocks.csv").open() as stream:
        prior = {int(r["slot"]): r["hash"] for r in csv.DictReader(stream) if int(r["slot"]) in HISTORIC}
    for s, n in HISTORIC.items():
        if blocks[s][EP + "block_number"] != n or text(blocks[s][EP + "block_hash"]) != prior[s]:
            raise ValueError(f"historic block identity {n}")
    return grid, {s: blocks[s] for s in HISTORIC}


def delivery_info(blocks, records):
    """G2 delivery keys, preserving every observed key and validating payout fields."""
    unique, keys, recipients = defaultdict(set), defaultdict(set), defaultdict(set)
    for r in records:
        s = r["slot"]
        if s not in blocks or r["block_hash"] != blocks[s][EP + "block_hash"]:
            continue
        if (r["block_number"] != blocks[s][EP + "block_number"] or r["meta_network_name"] != b"mainnet"
                or r["slot_start_date_time"] != seconds(s)):
            raise ValueError(f"{s}: invalid delivery")
        amount = wei(r["value"])
        unique[s].add((text(r["relay_name"]), amount))  # slot and canonical hash fixed
        if amount > 0:
            recipients[s].add(text(r["proposer_fee_recipient"]).lower())
            keys[s].add(text(r["builder_pubkey"]).lower())

    result = {}
    for slot in blocks:
        values = {v for _, v in unique[slot] if v > 0}
        if unique[slot] and (len(values) != 1 or len(recipients[slot]) != 1):
            raise ValueError(f"{slot}: ambiguous delivery amount or recipient")
        result[slot] = dict(delivered_wei=next(iter(values), None),
                            proposer_fee_recipient=next(iter(recipients[slot]), None),
                            delivery_relays="|".join(sorted({n for n, v in unique[slot] if v})),
                            delivery_pubkeys="|".join(sorted(keys[slot])),
                            delivery_zero_keys=sum(v == 0 for _, v in unique[slot]))
    return result


def metadata(day, grid, blocks):
    import pyarrow.parquet as pq
    path = FIXTURE if day == REFERENCE else DAILY[partition(DELIVERED, day)]
    fields = DELIVERY + ("builder_pubkey", "proposer_fee_recipient")
    records = pq.read_table(path, columns=list(fields), filters=[
        ("slot", ">=", grid.start), ("slot", "<", grid.stop)]).to_pylist()
    delivery = delivery_info(blocks, records)
    anchor = int(datetime.combine(day, ANCHOR.timetz()).timestamp())
    rows = {}
    for s, b in blocks.items():
        start = seconds(s)
        off = start - anchor if day != REFERENCE else None
        rows[s] = dict(date_utc=str(day), window="event" if day == EVENT else
                       ("reference" if day == REFERENCE else "control"), slot=s,
                       slot_start_utc=datetime.fromtimestamp(start, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                       offset_s=off, block_number=b[EP + "block_number"], block_hash=text(b[EP + "block_hash"]),
                       fee_recipient=text(b[EP + "fee_recipient"]).lower(),
                       base_fee_per_gas_wei=int.from_bytes(b[EP + "base_fee_per_gas"], "little"),
                       gas_used=b[EP + "gas_used"], tx_count=b[EP + "transactions_count"], **delivery[s])
    return rows
