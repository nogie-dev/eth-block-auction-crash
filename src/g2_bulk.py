"""Stream large Xatu Parquet inputs to local disk and record the response bodies."""
import argparse
import hashlib
import subprocess

from src.g2_xatu import CONTROLS, LOG, RAW, daily_rows, partition, utc

BIDS = "mev_relay_bid_trace"


def bid_path(day):
    return RAW / BIDS / f"{day}.parquet"


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as f:
        for data in iter(lambda: f.read(8 * 1024 ** 2), b""):
            digest.update(data)
    return digest.hexdigest()


def verify(path, url):
    rows, _ = daily_rows(path)
    query = f"| `{path.relative_to(RAW)}` | `GET {url}` | "
    result = f" | {rows} | `{sha256(path)}` | HTTP 200, {path.stat().st_size} B,"
    if not any(line.startswith(query) and result in line for line in LOG.read_text().splitlines()):
        raise ValueError(f"{path}: local data and provenance disagree")
    return rows


def collect(url, path):
    if path.exists():
        print("existing", path.name, verify(path, url), flush=True)
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    part = path.with_suffix(".parquet.part")
    if part.exists():
        raise FileExistsError(part)
    print(utc(), "GET", url, flush=True)
    proc = subprocess.run(["curl", "-q", "--silent", "--show-error", "--fail", "--max-time", "1800",
                           "--output", str(part), "--write-out", "%{http_code}", url],
                          stdout=subprocess.PIPE, text=True)
    stamp = utc()
    if not part.is_file():
        raise RuntimeError(f"{url}: curl {proc.returncode} HTTP {proc.stdout}, no output")
    size, digest = part.stat().st_size, sha256(part)
    rows, note = "?", "검증 실패"
    try:
        if proc.returncode or proc.stdout != "200":
            raise RuntimeError(f"{url}: curl {proc.returncode} HTTP {proc.stdout}")
        rows, note = daily_rows(part)
        part.rename(path)
    finally:
        name = (part if part.exists() else path).relative_to(RAW)
        with LOG.open("a", encoding="utf-8") as log:
            log.write(f"| `{name}` | `GET {url}` | {stamp} | {rows} | `{digest}` | "
                      f"HTTP {proc.stdout}, {size} B, {note} |\n")
        print(stamp, name, rows, size, digest, note, flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scope", choices=["controls"])
    parser.parse_args()
    for day in CONTROLS:
        collect(partition(BIDS, day), bid_path(day))


if __name__ == "__main__":
    main()
