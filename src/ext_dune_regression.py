"""Reuse the archived dRPC and Xatu evidence for E's two excluded blocks."""
import argparse
from collections import Counter

from src.ext_dune import DIR
from src.ext_evidence import emit, verify_day
from src.g2_bulk import REFERENCE
from src.g3_chain import metadata, window
from src.g3_execution import execute, receipts
from src.g3_flows import LINK, rules
from src.g3_inputs import HISTORIC
from src.g3_windows import csv_bytes


def build():
    verify_day(REFERENCE, {n-n%1000 for n in HISTORIC.values()})
    accounts = execute(metadata(REFERENCE, *window(REFERENCE)))
    tags = rules()
    records = []
    for n in sorted(HISTORIC.values()):
        b = accounts[n]
        for tx in receipts(n):
            h = tx["transactionHash"]
            counts = Counter()
            for log in tx["logs"]:
                topics = log["topics"]
                if not topics:
                    continue
                rule = tags.get((log["address"].lower().encode(),topics[0].lower().encode()))
                if not rule or "narrow" not in rule.groups:
                    continue
                counts[rule.name] += 1
                which = {"aave_v3_liquidation_call":1,"comet_buy_collateral":2}.get(rule.name)
                if which and topics[which].lower().encode().endswith(LINK):
                    counts["link"] += 1
            aave, absorb, buy = (counts[k] for k in ("aave_v3_liquidation_call","comet_absorb_debt","comet_buy_collateral"))
            if aave+absorb+buy:
                records.append(dict(block_number=n,block_hash=b.row["block_hash"],fee_recipient=b.row["fee_recipient"],
                                    tx_hash=h,tx_index=int(tx["transactionIndex"],16),aave_events=aave,
                                    absorb_events=absorb,buy_events=buy,link_events=counts["link"],
                                    deposit_wei=b.by_tx.get(h.encode(),0)))
    return {DIR/"regression.csv":csv_bytes(sorted(records,key=lambda r:(r["block_number"],r["tx_index"])))}


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify",action="store_true")
    emit(build(),parser.parse_args().verify)
