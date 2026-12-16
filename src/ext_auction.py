"""Task 3 feasibility. Inspect canonical-parent bids by relay, retaining raw time semantics."""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction as F
from statistics import median

from src.ext_evidence import ENTRY, REPORT, TARGETS, emit, verify_day
from src.ext_market import source
from src.ext_report import eth
from src.g2_bid_qa import EXTRA, count_times, wei
from src.g2_bids import batches, matching_parents
from src.g2_bulk import BIDS, bid_path, verify
from src.g2_coverage import EP, seconds
from src.g2_xatu import EVENT, partition
from src.g3_bids import RELAY, competition
from src.g3_chain import window
from src.g3_report import table
from src.g3_windows import DERIVED, csv_bytes, load_blocks, select, split_days


def cases(days):
    event, *controls = ([r for r in select(day, "focus") if r["br_adopted_offset_ms"] is not None]
                        for day in days.values())
    if not set(TARGETS) <= {r["block_number"] for r in event}:
        raise ValueError("post-hoc list includes a missing Regulated bid")
    mid = median(F(r["v_wei"]) for r in event)
    rules = [max(event, key=lambda r: r["v_wei"]), max(event, key=lambda r: r["pay_wei"] or 0),
             min(event, key=lambda r: (abs(r["v_wei"]-mid), r["block_number"])),
             max((r for day in controls for r in day), key=lambda r: r["v_wei"])]
    return event, rules


def read_bids(rows):
    import pyarrow as pa
    import pyarrow.compute as pc
    from datetime import date
    day, = {date.fromisoformat(r["date_utc"]) for r in rows}
    verify_day(day, [])
    verify(bid_path(day), partition(BIDS, day))
    _, chain = window(day)
    chosen = {r["slot"]: r for r in rows}
    selected = pa.array(sorted(chosen), type=pa.uint32())
    grid = range(min(chosen), max(chosen)+1)
    blocks = {s: chain[s] for s in chosen}
    for s, r in chosen.items():
        if (r["block_hash"].encode(), r["block_number"]) != (
                blocks[s][EP+"block_hash"], blocks[s][EP+"block_number"]):
            raise ValueError("wrong canonical block")
    parts = (b.filter(pc.is_in(b.column("slot"), value_set=selected)) for b in batches(day, EXTRA, grid))
    book, raw, qa, relays = defaultdict(dict), Counter(), Counter(), set()
    for batch, _ in matching_parents(grid, blocks, (p for p in parts if p.num_rows), qa, relays):
        count_times(batch, qa)
        fields = ("slot", "relay_name", "block_hash", "builder_pubkey", "timestamp_ms", "value")
        for s, name, h, key, ts, price in zip(*(batch.column(f).to_pylist() for f in fields)):
            if not (key and h and ts and ts > 0):
                raise ValueError("missing bid field")
            raw[s, name] += 1
            book[s, name][ts - 1000*seconds(s), wei(price), key, h] = None
    if qa["ms_nonpositive"] or qa["wrong_second"] or sum(raw.values()) != qa["matched_parent"]:
        raise ValueError("invalid bid timestamps or parent filter")
    print(day, "Q4", dict(qa), "unique by relay", sum(map(len, book.values())))
    return book, raw, sorted(relays), blocks


def relay_info(r, name, events, raw, parent):
    canonical = r["block_hash"].encode()
    hits = [e for e in events if e[3] == canonical]
    offsets = [e[0] for e in events]
    return dict(date_utc=r["date_utc"], block_number=r["block_number"], slot=r["slot"],
                parent_hash=parent.decode(), relay=name, matched_rows=raw, unique_bids=len(events),
                duplicate_rows=raw-len(events), distinct_ms=len(set(offsets)),
                first_offset_ms=min(offsets, default=None), last_offset_ms=max(offsets, default=None),
                pubkeys=len({e[2] for e in events}) if events else None, canonical_rows=len(hits),
                first_canonical_ms=min((e[0] for e in hits), default=None),
                canonical_amount_matches=sum(e[1] == r["delivered_wei"] for e in hits) if hits else None)


def summarize(rows, rules, l1):
    book, raw, relays, blocks = read_bids(rows)
    details, summary = [], []
    for r in rows:
        s, n = r["slot"], r["block_number"]
        info = [relay_info(r, name, book[s, name.encode()], raw[s, name.encode()], blocks[s][EP+"parent_hash"])
                for name in relays]
        details.extend(info)
        primary = book[s, RELAY]
        m = competition(primary, r["block_hash"].encode())
        for k, v in m.items():
            if (F(v) if k.endswith("_gap") and v is not None else v) != r[k]:
                raise ValueError(f"frozen Regulated metric mismatch: {n} {k}")
        if m["br_adopted_wei"] != r["delivered_wei"]:
            raise ValueError("canonical bid vs delivery")
        # Cross-relay count is a coverage diagnostic only. Never use it as a single auction.
        first = {}
        for name in relays:
            for ms, value, key, h in book[s, name.encode()]:
                q = h, key, value
                first[q] = min(ms, first.get(q, ms))
        txs = [t for t in l1 if t["block_number"] == n and t["entry_contract"] == ENTRY]
        summary.append(dict(date_utc=r["date_utc"], block_number=n, slot=s, block_hash=r["block_hash"],
                            posthoc=int(n in TARGETS),
                            rule_cases="|".join("G"+str(i) for i, b in enumerate(rules, 1) if n == b["block_number"]),
                            observed_relays=sum(d["unique_bids"] > 0 for d in info),
                            canonical_relays=sum(d["canonical_rows"] > 0 for d in info),
                            cross_relay_distinct=len(first), block_class=r["block_class"],
                            entry_broad_wei=sum(t["deposit_wei"] for t in txs),
                            entry_narrow_wei=sum(t["deposit_wei"] for t in txs if t["narrow_l1"]),
                            v_wei=r["v_wei"], pay_wei=r["pay_wei"], ref_wei=r["ref_wei"],
                            delivered_wei=r["delivered_wei"], **m))
    return summary, details


def extract():
    event, rules = cases(split_days(load_blocks()))
    txs = source("searcher-l1-txs")
    summary, details = summarize(event, rules, txs)
    control, other = summarize([rules[-1]], rules, txs)
    details.extend(other)
    targets = [r for r in summary if r["posthoc"]]
    for r in targets:
        print(r["block_number"], r["br_observed_bids"], r["br_adopted_offset_ms"], "ms", r["canonical_relays"],
              "relays", *(eth(r[k]) for k in ("entry_broad_wei", "v_wei", "pay_wei")))
    print("posthoc", len(targets), "primary unique", sum(r["br_observed_bids"] for r in targets),
          "delta wei", sum(abs(r["br_adopted_wei"] - r["delivered_wei"]) for r in targets))
    return summary, control, details


def report(summary, control, details):
    main = RELAY.decode()
    selected = [r for r in summary if r["posthoc"]]
    primary = {r["block_number"]: r for r in details if r["relay"] == main}
    recovered = [r for r in selected if r["br_adopted_offset_ms"] is not None
                 and r["br_adopted_wei"] == r["delivered_wei"]]
    total = sum(r["br_observed_bids"] for r in selected)
    doc = ["# 밀리초 경매 복원 가능성 · 사후 선정 블록\n"]
    put = doc.append
    put(f"[브리프](../docs/g3-extension-brief.md)에서 지정한 사후 사례 {len(selected)}개 중 "
        f"{len(recovered)}개에 {main}의 정규 부모 해시와 정규 블록 해시가 일치하는 입찰이 있다. "
        f"정규 부모에 대한 이 릴레이의 중복 제거 후 관측은 {total:,}건이다. "
        "정규 해시 입찰과 양수 전달값을 wei 단위로 대조했다. 수집된 릴레이별 관측 구간에 한해 밀리초 순서를 재구성할 수 있다.\n")
    put("## 사후 사례의 관측 범위\n")
    put("릴레이 수는 정규 부모 해시 관측 / 정규 블록 해시 관측 순이다. 나머지 열은 BloXroute Regulated 기준이다. "
        "시각은 슬롯 시작 대비 ms다. 채택은 정규 해시 입찰의 릴레이 기록 시각이다.\n")
    table(doc, ["블록", "슬롯", "릴레이 수", "입찰", "서로 다른 ms", "처음", "끝", "채택", "전달 차이 wei"],
          [[r["block_number"], r["slot"], f"{r['observed_relays']} / {r['canonical_relays']}", r["br_observed_bids"],
            d["distinct_ms"], d["first_offset_ms"], d["last_offset_ms"], r["br_adopted_offset_ms"],
            r["br_adopted_wei"]-r["delivered_wei"]] for r in selected for d in [primary[r["block_number"]]]])
    put("## 사후 사례의 거래별 입금 합계와 지급\n")
    put(f"[주요 실행 주소](searcher-market-structure.md) `{ENTRY}`의 L1 거래별 FR 직접 입금을 합산했다. "
        "V는 블록 전체 직접 입금과 우선순위 수수료의 합이고 Pay는 제안자 측 지급액이다. 단위는 ETH다.\n")
    table(doc, ["블록", "주요 주소 넓은 L1", "주요 주소 좁은 L1", "V", "Pay", "Ref"],
          [[r["block_number"], *(eth(r[k]) for k in ("entry_broad_wei", "entry_narrow_wei", "v_wei", "pay_wei", "ref_wei"))]
           for r in selected])
    put("브리프의 26559865와 26559891에 적힌 지급 근삿값에 대응하는 후보는 주요 주소의 넓은 L1 입금 합계다. "
        "원래 산식과 소수 자리 수가 없어 해당 열의 동일성은 미확정이다. 위 표의 V·Pay는 [동결 표](../data/derived/block-metrics.csv)에서 대조했다.\n")
    put("## 두 선두 교체 기준\n")
    put("채택 시각 및 슬롯 시작 직전 2초 동안의 선두 교체 횟수다. 구간 시작에 빈 상태로 시작해 공개키별 누적 최고가 또는 "
        "공개키별 가장 최근 입찰을 유지한다. 두 방식 모두 시각·금액 순으로 처리하고 완전 동률이면 파일 순서를 따른다. "
        "같은 ms 안의 실제 선후는 미확정이다. 가격 하향 갱신을 취소로 판정하지 않았다.\n")
    table(doc, ["블록", "채택 시점 공개키", "채택 최고가", "채택 최신가", "시작 최고가", "시작 최신가"],
          [[r["block_number"], r["br_adopted_n_pk"], *(r["br_"+t+"_lc_"+k] for t in ("adopted", "start")
            for k in ("max", "latest"))] for r in selected])
    put("## 규칙 사례와 재현\n")
    put(f"사건 집중 구간 중 주 릴레이에 채택 시각이 있는 {len(summary)}개 블록에서 G1은 V 최대, G2는 확인된 Pay 최대, "
        "G3은 V 중앙값에 가장 가까운 블록이다. G3 동률은 블록 번호가 작은 것을 택한다. "
        "G4는 비교 4주 집중 구간 중 채택 시각이 있는 블록의 V 최댓값이다.\n")
    table(doc, ["규칙", "날짜 UTC", "블록", "사후 사례와 중복", "V (ETH)", "채택 ms"],
          [[r["rule_cases"], r["date_utc"], r["block_number"], "예" if r["posthoc"] else "아니요",
            eth(r["v_wei"]), r["br_adopted_offset_ms"]] for r in summary+control if r["rule_cases"]])
    put("[사건 요약](../data/derived/auction-summary.csv) · [비교 사례](../data/derived/auction-control.csv) · "
        "[릴레이별 입찰 범위](../data/derived/auction-relay-coverage.csv) · [원장](../data/provenance.md)\n")
    put("기존 Xatu 입찰 원본에서 슬롯·정규 부모를 대조하고 릴레이·슬롯·부모 해시·블록 해시·공개키·금액·timestamp_ms로 "
        "중복을 제거했다. 릴레이 간 중복 제거 건수만 슬롯·블록 해시·공개키·금액별 최초 시각을 사용했다. "
        "미관측은 경쟁 부재를 뜻하지 않는다. 공개키 수는 운영자 수로 환산하지 않았다. "
        "전체 경매, 제안자 선택 시각, 비공개 주문은 식별할 수 없다.\n")
    put("```sh\nmake ext-auction\nmake ext-auction-verify\nmake check\n```\n")
    return "\n".join(doc)


def build():
    summary, control, details = extract()
    return {DERIVED/"auction-summary.csv": csv_bytes(summary), DERIVED/"auction-control.csv": csv_bytes(control),
            DERIVED/"auction-relay-coverage.csv": csv_bytes(details),
            REPORT/"auction-microstructure.md": report(summary, control, details).encode()}


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--verify", action="store_true")
    args = cli.parse_args()
    emit(build(), args.verify)
