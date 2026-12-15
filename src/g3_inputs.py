"""Collect only missing G3 inputs. Verify previously collected files offline by default."""
import argparse
import json
import subprocess

from src.g2_bulk import BIDS, FIXTURE, REFERENCE, bid_path, collect, execution_files, sha256, verify
from src.g2_execution import chunks
from src.g2_xatu import (BEACON, DAILY, DAYS, DELIVERED, EXECUTION, LOG, RAW, XATU,
                         execution_url, partition, utc)
from src.probe_sources import SCOUT

HEAD = "canonical_execution_block"
HISTORIC = {12775593: 23549963, 12775605: 23549975}


def execution_path(table, chunk):
    return RAW / table / f"{chunk}.parquet"


def additional():
    prior, = {n - n % 1000 for n in HISTORIC.values()}
    yield partition(BEACON, REFERENCE), RAW / BEACON / f"{REFERENCE}.parquet"
    for table in EXECUTION[:2]:  # Zero-row historic Xatu logs. Use canonical receipts below.
        yield execution_url(table, prior), execution_path(table, prior)
    for chunk in [prior, *sorted(chunks())]:
        yield f"{XATU}{HEAD}/1000/{chunk}.parquet", execution_path(HEAD, chunk)
    yield partition(BIDS, REFERENCE), bid_path(REFERENCE)


def inputs():
    yield from DAILY.items()
    yield from execution_files()
    yield partition(DELIVERED, REFERENCE), FIXTURE
    for day in DAYS:
        yield partition(BIDS, day), bid_path(day)
    yield from additional()


RPC = "https://eth.drpc.org"


def receipt_path(number):
    return RAW / "regression" / f"drpc-receipts-{number}.json"


def rpc_rows(url, path, method, param, fetch):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method,
                       "params": [param]}, separators=(",", ":"))
    query = f"| `{path.relative_to(RAW)}` | `POST {url} {body}` | "
    if fetch and not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        proc = subprocess.run(["curl", "-q", "-sS", "--max-time", "90", "-H",
                               "Content-Type: application/json", "--data-binary", body,
                               "-o", str(path), "-w", "%{http_code}", url],
                              stdout=subprocess.PIPE, text=True)
        stamp = utc()
        if not path.exists():
            raise RuntimeError(f"RPC returned no body for {path}")
        count = 0
        try:
            data = json.loads(path.read_bytes())
            if proc.returncode or proc.stdout != "200" or not data.get("result"):
                raise ValueError((proc.returncode, proc.stdout, data.get("error")))
            count = len(data["result"]) if isinstance(data["result"], list) else 1
        finally:
            with LOG.open("a", encoding="utf-8") as log:
                log.write(f"{query}{stamp} | {count} | `{sha256(path)}` | "
                          f"HTTP {proc.stdout}, {path.stat().st_size} B, 영수증 |\n")
    rows = json.loads(path.read_bytes())["result"]
    if isinstance(rows, dict):
        rows = [rows]
    info = f" | {len(rows)} | `{sha256(path)}` | HTTP 200, {path.stat().st_size} B,"
    if not rows or not any(line.startswith(query) and info in line for line in LOG.read_text().splitlines()):
        raise ValueError(f"{path}: receipt metadata mismatch")
    return rows


def receipts(number, fetch=False):
    return rpc_rows(RPC, receipt_path(number), "eth_getBlockReceipts", hex(number), fetch)


def crosscheck(row, fetch=False):
    tx = row["transactionHash"]
    path = RAW / "regression" / f"blockscout-{tx}.json"
    sample, = rpc_rows(SCOUT + "/eth-rpc", path, "eth_getTransactionReceipt", tx, fetch)
    fields = ("blockHash", "transactionHash", "transactionIndex", "status", "gasUsed",
              "effectiveGasPrice")
    def events(receipt):
        return [(int(r["logIndex"], 16), r["address"], r["topics"], r["data"])
                for r in receipt["logs"]]
    if any(row[k] != sample[k] for k in fields) or events(row) != events(sample):
        raise ValueError(f"Blockscout mismatch {tx}")
    print("Blockscout match", tx, len(events(sample)), "logs")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--collect", action="store_true")
    fetch = parser.parse_args().collect
    if fetch:
        for url, path in additional():
            collect(url, path)
    else:
        paths = dict(inputs())
        for url, path in paths.items():
            verify(path, url)
        print("verified Parquet files", len(paths), "bytes", sum(p.stat().st_size for p in paths.values()))
    for number in HISTORIC.values():
        rows = receipts(number, fetch=fetch)
        print(number, "receipts", len(rows), "logs", sum(len(r["logs"]) for r in rows))
        crosscheck(min(rows, key=lambda r: int(r["transactionIndex"], 16)), fetch)
