"""Rebuild the G3 results from the frozen block table and three offline extracts."""
import argparse
from hashlib import sha256

from src.g3_charts import render
from src.g3_plot_data import chart_tables
from src.g3_report import LABELS, fmt, report
from src.g3_supplement import read_sources, reconcile
from src.g3_windows import (DERIVED, ROOT, correlations, csv_bytes, intervals, load_blocks,
                            match, select, split_days)


def build():
    days = split_days(load_blocks())
    focus = select(next(iter(days.values())), "focus")
    windows, comparisons = intervals(days)
    pair, audit = match(focus)
    ranks = correlations(focus)
    sources = read_sources()
    protocols = reconcile(days, pair, sources)
    plots = chart_tables(days, pair, sources)
    tables = {"window-metrics": windows, "window-comparison": comparisons,
              "q5-candidates": audit, "q5-spearman": ranks, "focus-protocols": protocols, **plots}
    files = {DERIVED / f"{name}.csv": csv_bytes(rows) for name, rows in tables.items()}
    files[ROOT / "reports/g3-results.md"] = report(
        days, comparisons, pair, audit, ranks, plots, sources, protocols).encode()
    images = render(plots, sources["anatomy-txs"])
    for name, png in images.items():
        files[ROOT / "reports/figures" / f"{name}.png"] = png
    for r in comparisons:
        k = r["metric"]
        if r["period"] == "focus" and not r["shift_s"] and k in (
                "broad_l1_tx", "narrow_l1_tx", "broad_l1_dep_share", "v_sum_eth",
                "v_median_eth", "gross_ratio", "br_adopted_n_pk_obs", "br_adopted_n_pk_median"):
            print(LABELS[k], *(fmt(k, r[col]) for col in ("event", "control_mean", "control_min",
                                                         "control_max")))
    print("Q5", [(r["role"], r["block_number"], r["broad_l1_tx"]) for r in audit[:len(pair)]])
    for r in sources["anatomy-txs"]:
        if r["rank"] in (1, 10):
            print(r["role"], "top", r["rank"], "cumulative", fmt("gross_ratio", r["cumulative_share"]))
    for p in protocols:
        if p["window"] == "event" and p["definition"] == "broad":
            print("L1", p["protocol"], p["l1_tx"], p["positive_tx"], fmt("dep_eth", p["deposit_eth"]),
                  fmt("broad_l1_dep_share", p["share_of_l1"]))
    print("Spearman", [(r["positive_l1_c1"], r["c1_n"], r["rho"]) for r in ranks])
    print("Rows", {k: len(v) for k, v in tables.items()})
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true", help="compare bytes without updating outputs")
    verify = parser.parse_args().verify
    files = build()
    for path, payload in files.items():
        if verify:
            if path.read_bytes() != payload:
                raise ValueError(f"reproduction mismatch at {path}")
        else:
            path.parent.mkdir(exist_ok=True, parents=True)
            path.write_bytes(payload)
        print(path.relative_to(ROOT), len(payload), sha256(payload).hexdigest())
    print("verified" if verify else "generated", len(files), "files")


if __name__ == "__main__":
    main()
