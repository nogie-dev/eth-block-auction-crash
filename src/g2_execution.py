"""HEAD all required execution chunks. Sample only the earliest control chunk."""
import argparse
import io
import json
import tempfile
from urllib.request import Request

from src.g2_coverage import BEACON, EP, canonical, read, slots
from src.g2_xatu import CONTROLS, DAYS, EXECUTION, RAW, download, execution_url
from src.probe_sources import SourceBlocked, open_curl, utc

HEAD_LOG = RAW / "execution-head.json"


def chunks():
    targets = {}
    for day in DAYS:
        blocks, _ = canonical(slots(day), read(day, BEACON))
        for block in blocks.values():
            number = block[EP + "block_number"]
            targets[number - number % 1000] = str(day)
    return targets


def probe(targets):
    results = {}
    for chunk, day in targets.items():
        for table in EXECUTION:
            url = execution_url(table, chunk)
            with open_curl(Request(url, method="HEAD")) as response:
                code = response.status
                size = int(response.headers.get("Content-Length", 0))
                results[url] = dict(day=day, stamp=utc(), status=code, size=size,
                                    ranges=response.headers.get("Accept-Ranges"))
                print(chunk, table, results[url], flush=True)
                HEAD_LOG.write_text(json.dumps(results, indent=2) + "\n")
                if code not in (200, 404):
                    raise SourceBlocked(f"{url}: HTTP {code}")


def footer(path):
    import pyarrow.parquet as pq
    tail = path.read_bytes()
    size = int.from_bytes(tail[-8:-4], "little")
    if tail[-4:] != b"PAR1" or size + 8 > len(tail):
        raise ValueError(f"{path}: incomplete Parquet footer ({size} metadata bytes)")
    return pq.read_metadata(io.BytesIO(b"PAR1" + tail))


def sample(table, chunk, size, fetch):
    import pyarrow.parquet as pq
    url = execution_url(table, chunk)
    directory = RAW / "sample" / table
    tail = directory / f"{chunk}.footer"
    offset = size - 65536
    if fetch and not tail.exists():
        def inspect(path):
            meta = footer(path)
            return "해당 없음", f"footer, 원본 {meta.num_rows}행"
        download(url, tail, inspect, (offset, size-1, size))
    meta = footer(tail)
    schema = meta.schema.to_arrow_schema()
    print(table, chunk, "rows", meta.num_rows, "row groups", meta.num_row_groups, flush=True)
    print(", ".join(f"{f.name}={f.type}" for f in schema))
    rg = meta.row_group(0)
    col, = [rg.column(i) for i in range(rg.num_columns) if rg.column(i).path_in_schema == "block_number"]
    start = col.dictionary_page_offset if col.has_dictionary_page else col.data_page_offset
    end = start + col.total_compressed_size - 1
    column = directory / f"{chunk}.block_number"
    if fetch and not column.exists():
        download(url, column, lambda path: (rg.num_rows, "row group 0, block_number"),
                 (start, end, size))
    raw = column.read_bytes()
    if len(raw) != col.total_compressed_size:
        raise ValueError("wrong block_number column size")
    # Preserve original Parquet offsets using a temporary sparse file. No other column is read.
    with tempfile.TemporaryFile(dir=directory) as f:
        f.write(b"PAR1")
        f.seek(offset)
        f.write(tail.read_bytes())
        f.seek(start)
        f.write(raw)
        f.seek(0)
        pf = pq.ParquetFile(f, metadata=meta, pre_buffer=False)
        data = pf.read_row_group(0, columns=["block_number"], use_threads=False)
        import pyarrow.compute as pc
        bounds = pc.min_max(data.column(0)).as_py()
        if (data.num_rows != rg.num_rows or data.column(0).null_count or
                not chunk <= bounds["min"] <= bounds["max"] < chunk + 1000):
            raise ValueError("invalid sampled block numbers")
        print("block_number only", len(raw), "bytes", data.num_rows, "rows", bounds)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--head", action="store_true", help="query sizes for the five windows")
    parser.add_argument("--sample", action="store_true", help="fetch missing control samples")
    args = parser.parse_args()
    targets = chunks()
    if args.head:
        probe(targets)
    heads = json.loads(HEAD_LOG.read_text())
    for chunk, day in targets.items():
        group = [heads[execution_url(t, chunk)] for t in EXECUTION]
        print(day, chunk, [(h["stamp"], h["status"], h["size"]) for h in group])
    for table in EXECUTION:
        found = [c for c in targets if heads[execution_url(table, c)]["status"] == 200
                 and heads[execution_url(table, c)]["size"] > 0]
        print(table, "available", len(found), "of", len(targets),
              "bytes", sum(heads[execution_url(table, c)]["size"] for c in found))
        controls = [c for c in found if targets[c] == str(CONTROLS[0])]
        if controls and (args.sample or not args.head):
            chunk = min(controls)
            sample(table, chunk, heads[execution_url(table, chunk)]["size"], args.sample)


if __name__ == "__main__":
    main()
