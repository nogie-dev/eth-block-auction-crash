"""Offline G3 block table, historic regression and reproducible numeric QA."""
import argparse
import csv
import hashlib
import io
from collections import Counter
from decimal import Decimal
from statistics import median

from src.g2_bid_qa import PRIOR, WEI
from src.g2_bulk import REFERENCE, sha256
from src.g2_xatu import DAYS, LOG
from src.g3_bids import evaluate
from src.g3_chain import metadata, window
from src.g3_execution import execute
from src.g3_flows import ALLOWLIST, rules
from src.g3_inputs import HISTORIC

OUTPUT = LOG.parent / "derived" / "block-metrics.csv"
# G2 coverage by UTC window, from reports/g2-coverage.md
COVERAGE = dict(zip(DAYS, [(596, 283), (600, 191), (600, 189), (597, 224), (599, 145)]))


def eth(wei):
    return format(Decimal(wei) / WEI, ".18f")


def regression(blocks):
    with (PRIOR / "cohort100.csv").open() as stream:
        prior = {int(r["block"]): r for r in csv.DictReader(stream)}
    for n, block in blocks.items():
        row, old = block.row, prior[n]
        delta = row["delivered_wei"] - int(Decimal(old["bid_eth"]) * WEI)
        if (row["block_class"] != "C1" or row["narrow_l1_tx"] != int(old["liquidation_tx"])
                or row["narrow_link_tx"] != int(old["link_tx"])
                or round(Decimal(eth(row["pay_wei"])), 2) != round(Decimal(old["bid_eth"]), 2)):
            raise ValueError(f"historical regression mismatch at {n}")
        print("REG", n, "delivery", eth(row["delivered_wei"]), "prior CSV delta wei", delta,
              "P Dep V Ref Pay", *(eth(row[k + "_wei"]) for k in ("p", "dep", "v", "ref", "pay")),
              "route", row["pay_route"], "relays", row["delivery_relays"],
              "zero keys", row["delivery_zero_keys"])
        print("REG", n, "deposits L1 L2 L2-only LINK tx", *(row[k] for k in (
            "dep_tx_count", "narrow_l1_tx", "narrow_l2_tx", "narrow_l2_only_tx", "narrow_link_tx")),
              "LINK", eth(row["narrow_link_dep_wei"]), "share", row["narrow_link_dep_share"],
              "payout", row["payout_ratio"], "BR adopted", row["br_adopted_offset_ms"],
              "start N G max latest", *(row["br_start_" + k] for k in ("n_pk", "gap", "lc_max", "lc_latest")))
    block = blocks[23549975]
    row = block.row
    with (PRIOR / "payments72.csv").open() as stream:
        old = list(csv.DictReader(stream))
    old_dep = {r["tx_hash"].encode(): int(Decimal(r["direct_to_fee_recipient_ETH"]) * WEI) for r in old}
    if (len(old_dep) != row["tx_count"] or any(block.by_tx[h] != v for h, v in old_dep.items())
            or sum(old_dep.values()) != row["dep_wei"]):
        raise ValueError("historical per-transaction deposits")
    for r in old:
        tags = set(r["event_tags"].split("+"))
        expected = {"narrow_l1": bool(tags & {"AbsorbDebt", "AaveV3"}),
                    "narrow_l2": "BuyCollateral" in tags, "narrow_link": "LINK" in tags}
        found = block.tags.get(r["tx_hash"].encode(), set())
        if any((k in found) != v for k, v in expected.items()):
            raise ValueError(f"historical tag mismatch at {r['index']}")
    tip_fixture = Decimal("0.092013")
    if (row["pay_wei"] != 411531438495693134164 or row["dep_wei"] != 483589387778364301828
            or round(Decimal(eth(row["p_wei"])), 6) != tip_fixture or row["dep_tx_count"] != 43
            or round(Decimal(row["narrow_link_dep_share"]) * 100, 2) != Decimal("74.05")
            or round(Decimal(row["payout_ratio"]) * 100, 2) != Decimal("85.08")):
        raise ValueError("G0 historic fixture mismatch")
    old_ratio = Decimal(row["pay_wei"]) / (row["dep_wei"] + tip_fixture * WEI)
    print("REG payment and tag matches", len(old_dep), "P delta wei",
          row["p_wei"] - int(tip_fixture * WEI), "prior P ratio", old_ratio,
          "ratio difference pp", (Decimal(row["payout_ratio"]) - old_ratio) * 100)
    keys = [blocks[n].row["delivery_pubkeys"] for n in HISTORIC.values()]
    print("REG E7", keys, "same unique full key", len(set(keys)) == 1 and bool(keys[0]) and "|" not in keys[0])


def verify(row):
    c1 = row["block_class"] == "C1"
    if (row["dep_top_wei"] + row["dep_internal_wei"] != row["dep_wei"]
            or row["dep_wei"] + row["p_wei"] != row["v_wei"]
            or row["ref_top_wei"] + row["ref_internal_wei"] != row["ref_wei"]
            or row["ref_wei"] + (row["pay_wei"] or 0) != row["fr_out_wei"]
            or row["net_wei"] != row["v_wei"] - row["ref_wei"]
            or (row["pay_wei"] is not None) != c1
            or (c1 and row["pay_wei"] != row["delivered_wei"])
            or (row["payout_ratio"] is not None) != (c1 and row["v_wei"] > 0)
            or (row["payout_net_ratio"] is not None) != (c1 and row["net_wei"] != 0)):
        raise ValueError(f"accounting {row['slot']}")
    for layer in ("l1", "l2"):
        for field in ("_tx", "_dep_wei"):
            if row["narrow_" + layer + field] > row["broad_" + layer + field]:
                raise ValueError(f"narrow subset {row['slot']}")
    for mode in ("adopted", "start"):
        p = f"br_{mode}_"
        n = row[p + "n_pk"]
        if (row[p + "gap"] is not None) != bool(n and n >= 2 and row[p + "top_wei"]):
            raise ValueError("undefined competition gap")
    if ((row["br_adopted_offset_ms"] is None) != (row["br_adopted_n_pk"] is None)
            or (row["br_adopted_wei"] is not None and row["delivered_wei"] is not None
                and row["delivered_wei"] != row["br_adopted_wei"])):
        raise ValueError(f"adopted amount or time mismatch {row['slot']}")


def process(day):
    grid, blocks = window(day)
    rows = metadata(day, grid, blocks)
    accounts = execute(rows)
    bids = evaluate(day, grid, blocks)
    for slot, row in rows.items():
        row.update(bids[slot])
        verify(row)
    observed = sum(r["br_adopted_offset_ms"] is not None for r in rows.values())
    if day == REFERENCE:
        regression(accounts)
    elif (len(rows), observed) != COVERAGE[day]:
        raise ValueError(f"{day}: G2 coverage regression")
    return list(rows.values())


def qa(label, rows):
    classes = Counter(r["block_class"] for r in rows)
    c1 = [r for r in rows if r["block_class"] == "C1"]
    c3 = [r for r in rows if r["block_class"] == "C3"]
    print("QA", label, len(rows), "C1-C4", *(classes[f"C{i}"] for i in range(1, 5)),
          "tx", sum(r["tx_count"] for r in rows), "zero Dep", sum(not r["dep_wei"] for r in rows),
          "tokens", sum(r["token_in_count"] for r in rows),
          "multi-key delivery", sum("|" in r["delivery_pubkeys"] for r in rows))
    print("C3", label, "no eligible leg", sum(not r["proposer_candidates"] for r in c3),
          "exact other", sum(bool(r["recipient_exact_count"]) for r in c3),
          "total exact", sum(r["recipient_delta_wei"] == 0 for r in c3),
          "sum delta", eth(sum(r["delta_wei"] for r in c3)),
          "max abs", eth(max((abs(r["delta_wei"]) for r in c3), default=0)))
    for flag in ("adopted", "start"):
        key = "br_" + flag + "_"
        print("BR", label, flag, "N G LC", *(sum(r[key + k] is not None for r in rows)
                                             for k in ("n_pk", "gap", "lc_max", "lc_latest")),
              "N=0", sum(r[key + "n_pk"] == 0 for r in rows))
    for prefix in ("broad", "narrow"):
        print(label, prefix, "L1 L2 L2-only", *(sum(r[prefix + k] for r in rows)
                                               for k in ("_l1_tx", "_l2_tx", "_l2_only_tx")))
    for d in ("v_wei", "net_wei"):
        valid = [r for r in c1 if r[d] != 0]
        if not valid:
            continue
        aggregate = Decimal(sum(r["pay_wei"] for r in c1)) / sum(r[d] for r in c1)
        med = median(Decimal(r["pay_wei"]) / r[d] for r in valid)
        print(label, d, len(valid), f"sum {aggregate:.6%} median {med:.6%}")
    print(label, "C1 Ref>0", sum(r["ref_wei"] > 0 for r in c1),
          "top", eth(sum(r["ref_top_wei"] for r in c1)),
          "internal", eth(sum(r["ref_internal_wei"] for r in c1)),
          "V=0", sum(not r["v_wei"] for r in rows),
          "nonpositive net", sum(r["net_wei"] <= 0 for r in c1), flush=True)


def audit_table(rows):
    for key in ("slot", "block_number", "block_hash"):
        if len({r[key] for r in rows}) != len(rows):
            raise ValueError(f"duplicate canonical {key}")
    for day in DAYS:
        subset = [r for r in rows if r["date_utc"] == str(day)]
        focus = []
        for shift in (-300, -60, 0, 60, 300):
            group = [r for r in subset if shift - 600 <= r["offset_s"] < shift + 600]
            focus.append((shift, len(group), sum(r["block_class"] == "C1" for r in group)))
        print(day, "shift s, canonical, C1", focus)
    print("C1 routes", Counter(r["pay_route"].split("_")[0] for r in rows if r["pay_route"]))
    print("C3 eligible, other exact, negative delta",
          Counter((r["proposer_candidates"], r["recipient_exact_count"], r["delta_wei"] < 0)
                  for r in rows if r["block_class"] == "C3"))
    print("nonpositive C1 net", [(r["block_number"], r["net_wei"]) for r in rows
                                if r["block_class"] == "C1" and r["net_wei"] <= 0])
    print("payout above one gross/net", *(sum(Decimal(r[k] or 0) > 1 for r in rows)
                                          for k in ("payout_ratio", "payout_net_ratio")))
    observed = [r for r in rows if r["br_adopted_wei"] is not None]
    print("BR unique", sum(r["br_observed_bids"] for r in rows),
          "BR delivery match", sum(r["br_adopted_wei"] == r["delivered_wei"] for r in observed),
          "BR without delivery", [r["block_number"] for r in observed if r["delivered_wei"] is None])


def render(rows):
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return buf.getvalue().encode()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--verify", action="store_true", help="compare recomputed bytes, do not write")
    mode.add_argument("--regression-only", action="store_true")
    args = parser.parse_args()
    print("allowlist", sha256(ALLOWLIST), "keys", len(rules()))
    process(REFERENCE)
    if args.regression_only:
        return
    table = []
    for day in DAYS:
        rows = process(day)
        qa(day, rows)
        table.extend(rows)
    qa("controls", [r for r in table if r["window"] == "control"])
    qa("all", table)
    audit_table(table)
    payload = render(table)
    if args.verify:
        if OUTPUT.read_bytes() != payload:
            raise ValueError(f"changed output {OUTPUT}")
    else:
        OUTPUT.parent.mkdir(exist_ok=True)
        OUTPUT.write_bytes(payload)
    print("verified" if args.verify else "generated", len(table), "blocks", len(table[0]), "columns",
          len(payload), "bytes", hashlib.sha256(payload).hexdigest())


if __name__ == "__main__":
    main()
