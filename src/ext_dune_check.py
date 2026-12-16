"""Reconcile the public Dune CSVs offline. No API key or untracked source files required."""
import argparse
import csv
import io
import re
from collections import Counter, defaultdict
from datetime import timedelta
from decimal import Decimal
from fractions import Fraction

from src.ext_dune import DIR, LEDGER, ROOT, SQL, digest
from src.ext_dune_sql import START, END, g_sql, other_pairs
from src.ext_evidence import ENTRY, SAFE, REPORT, emit, safe_tree
from src.ext_market import grouped, source
from src.ext_outflows import REFUND
from src.g3_flows import rules
from src.g3_windows import DERIVED, csv_bytes, load_blocks, select, split_days

NULL = "<nil>"
AMOUNTS = ("deposit_tx","dep_wei","dep_plus_tip_wei")
FIELD = ("block_number","block_hash","fee_recipient")
REG = {23549963,23549975}


def require(ok, note):
    if not ok:
        raise ValueError(note)


def read_file(name):
    data = (DIR/(name+".csv")).read_bytes()
    rows = list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"))))
    if name == "regression":
        require(digest(data)=="f184db02c9bd3afc44c4e441daaea6c81c0e40af82599ec8d26ff1771a7afe7a",name)
        return rows
    lines = LEDGER.read_text().splitlines()
    sql = (SQL/(name+".sql")).read_bytes()
    hit, = [line for line in lines if f"(derived/dune/{name}.csv)" in line and digest(data) in line]
    eid = re.search(r"/execution/([A-Z0-9]+)/results/csv",hit).group(1)
    require(f"| {len(rows)} |" in hit and f"200 · {len(data)}" in hit, name+" count")
    require(any(digest(sql) in l and eid in l and "sql/execute" in l for l in lines),name+" SQL digest")
    require(any(eid in l and "QUERY_STATE_COMPLETED" in l and "execution_started_at=" in l for l in lines),name+" incomplete")
    print(name,eid,len(rows),digest(data))
    return rows


def exact(a,b,keys):
    for k in keys:
        require(str(a[k])==str(b[k]),f"mismatch {k} at {a.get('block_number')} {a[k]} {b[k]}")


def unique(rows,key):
    result = {r[key]:r for r in rows}
    require(len(rows)==len(result),f"duplicate {key}")
    return result


def safe_rows(a,b,focus):
    frozen = unique(source("searcher-safe-coverage"),"block_number")
    wanted = {(p["tx_hash"],p["trace_path"]):p for p in source("searcher-safe-paths")}
    require(len(wanted)==len(source("searcher-safe-paths")),"duplicate archived path")
    blocks = {**{n:r for n,r in frozen.items() if n<23550000},**focus}
    require({int(r["block_number"]) for r in a}==set(frozen)-set(blocks),"A coverage")
    require({int(r["block_number"]) for r in b}==set(blocks),"B coverage")
    out, paths = [], []
    for key, rows in sorted(grouped(a+b,"block_number").items()):
        n = int(key)
        old = frozen[n]
        r = rows[0]
        exact(r,old,FIELD[:2])
        if n in focus:
            exact(r,focus[n],FIELD+("gas_used",))
            require(int(r["transactions"])==focus[n]["tx_count"],"B transaction count")
        for t in rows:
            exact(t,r,tuple(r)[:10])
        require(r["gas_used"]==r["tx_gas"] and r["transactions"]==r["root_count"] and
                int(r["root_count"])+int(r["children"])==int(r["trace_count"]) and int(r["root_count"])>0,
                "source coverage "+key)
        txs = grouped([t for t in rows if t["tx_hash"]!=NULL],"tx_hash")
        if not old["el_covered"]:
            require(len([h for h,g in txs.items() if g[0]["tx_ok"]=="true"])==int(r["successful"]), "A roots")
        found = []
        for h,group in txs.items():
            tree = {}
            for t in group:
                exact(t,group[0],("tx_index","sender","root_to","root_wei","tx_ok","candidate"))
                require(t["tx_success"]==t["tx_ok"],"transaction status")
                path = () if t["trace_path"]=="root" else tuple(t["trace_path"].encode().split(b"_"))
                require(path not in tree,"duplicate Dune trace")
                tree[path] = (t["src"].encode(),t["dst"].encode(),int(t["amount_wei"]),t["trace_kind"].encode(),
                              t["trace_ok"]!="true" or t["trace_error"] not in (NULL,""),t["call_type"].encode())
            require(() in tree and all(not p or p[:-1] in tree for p in tree),"missing parent")
            target = tree[()][1] if t["root_to"]==NULL else t["root_to"].encode()
            for path in safe_tree(tree,t["tx_ok"]=="true",t["sender"].encode(),target,int(t["root_wei"])):
                require(t["sender"]==t["fee_recipient"] and h!=focus.get(n,{}).get("pay_tx"),"non-FR or Pay")
                visit = dict(block_number=n,block_hash=r["block_hash"],fee_recipient=r["fee_recipient"],
                             tx_index=t["tx_index"],tx_hash=h,root_to=t["root_to"],root_wei=t["root_wei"],**path)
                if old["el_covered"]:
                    match = wanted.pop((h,path["trace_path"]))
                    exact(visit,match,[k for k in visit if k!="received_eth"])
                found.append(visit)
        received = sum(t["received_wei"] for t in found)
        if old["el_covered"]:
            require(received==old["received_wei"] and len(found)==old["path_count"],"B path total")
        paths.extend(found)
        out.append(dict(query="B" if old["el_covered"] else "A",date_utc=old["date_utc"],block_number=n,
                        block_hash=r["block_hash"],fee_recipient=r["fee_recipient"],block_class=old["block_class"],
                        transactions=r["transactions"],traces=r["trace_count"],safe_tx=len({t["tx_hash"] for t in found}),
                        safe_paths=len(found),received_wei=received,xatu_wei=old["received_wei"],
                        delta_wei=received-old["received_wei"] if old["el_covered"] else None))
    require(not wanted,"missing Safe receipts")
    return out,paths


def entry_rows(rows,focus):
    mapping = rules()
    wanted = unique([r for r in source("searcher-l1-txs") if r["block_number"] in focus and
                     r["entry_contract"]==ENTRY],"tx_hash")
    out = []
    for h,t in unique(rows,"tx_hash").items():
        require(t["entry_contract"]==ENTRY,"wrong address")
        exact(t,focus[int(t["block_number"])],FIELD)
        tags = set()
        for pair in t["event_keys"].split("|") if t["event_keys"]!=NULL else []:
            spec = mapping.get(tuple(("0x"+s).encode() for s in pair.split(":")))
            if spec and spec.layer=="L1":
                tags.update(spec.groups)
        if "broad" not in tags:
            continue
        old = wanted.pop(h)
        exact(t,old,FIELD+("tx_index","tx_from","entry_contract","deposit_wei"))
        payers = ["0x"+s for s in t["payers"].split("|")] if t["payers"]!=NULL else []
        require("|".join(sorted(payers))==old["deposit_sources"], "actual payers")
        require(old["broad_l1"]==1 and old["narrow_l1"]==int("narrow" in tags),"L1 mismatch")
        out.append(dict(block_number=int(t["block_number"]),tx_hash=h,tx_index=t["tx_index"],sender=t["tx_from"],
                        fee_recipient=t["fee_recipient"],broad_l1=1,narrow_l1=int("narrow" in tags),
                        deposit_wei=int(t["deposit_wei"]),xatu_wei=old["deposit_wei"],
                        events=len(t["event_keys"].split("|")),delta_wei=int(t["deposit_wei"])-old["deposit_wei"]))
    require(not wanted,"missing C transactions")
    return out


def historical(rows,coverage):
    with (ROOT/"prior-2025-1010/cohort100.csv").open() as stream:
        prior = unique(list(csv.DictReader(stream)),"block")
    require({int(t["block_number"]) for t in rows}=={int(k) for k in prior}-REG,"E coverage")
    rows = rows+read_file("regression")
    grouped_rows = grouped(rows,"block_number")
    require(grouped_rows.keys()==prior.keys(),"prior range")
    archive = unique(coverage,"block_number")
    result=[]
    for key,g in sorted(grouped_rows.items()):
        n = int(key)
        for t in g:
            exact(t,archive[n],FIELD)
        events = [r for r in g if r["tx_hash"]!=NULL]
        unique(events,"tx_hash")
        l1 = [r for r in events if int(r["aave_events"])+int(r["absorb_events"])>0]
        stats = {k:sum(int(r[k]) for r in events) for k in ("aave_events","absorb_events","buy_events")}
        stats.update(liquidation_tx=len(l1),link_tx=sum(int(r["link_events"])>0 for r in events))
        exact(stats,prior[key],stats.keys())
        result.append(dict(block_number=n,source="G3 receipts" if n in REG else "Dune E",**stats,
                           l1_dep_wei=sum(int(t["deposit_wei"]) for t in l1),
                           cohort_tx=int(prior[key]["liquidation_tx"]),tx_diff=0))
    return result


def values(rows,focus):
    by_n = unique(rows,"block_number")
    require({int(k) for k in by_n}==set(focus),"F coverage")
    out=[]
    for s,t in by_n.items():
        old=focus[int(s)]
        exact(t,old,FIELD+("gas_used","dep_tx_count"))
        require(t["gas_used"]==t["tx_gas"] and t["bad_price"]=="0" and
                int(t["base_fee_per_gas"])==old["base_fee_per_gas_wei"] and
                int(t["transactions"])==old["tx_count"],"F input mismatch")
        row=dict(block_number=int(s),block_hash=t["block_hash"],fee_recipient=t["fee_recipient"])
        for k in ("dep_wei","p_wei","v_wei"):
            row[k]=int(t[k])
            row["delta_"+k]=int(t[k])-old[k]
            require(row["delta_"+k]==0,"F value difference "+k+" "+s)
        out.append(row)
    return out

def baseline(focus):
    joint = defaultdict(Counter)
    pairs = defaultdict(Counter)
    other = defaultdict(Counter)
    checks = read_file("Gcheck")
    unique(checks,"block_number")
    require(all(all(int(t[k])==0 for k in ("tx_count","gas_used","tx_gas","bad_tx")) for t in checks),
            "G guard raised for nonempty blocks")
    counts = Counter()
    high,low = 0,None
    event = sorted(focus)
    totals = Counter()
    middle = START + timedelta(days=1)
    for name,begin,end in [("G1a",START,middle),("G2",middle,END)]:
        require(g_sql(begin,end)==(SQL/f"{name}.sql").read_text(),"G window or thresholds")
        rows=read_file(name)
        overall, = [r for r in rows if r["scope"]=="all"]
        n=int(overall["blocks"])
        lo,hi=int(overall["first_block"]),int(overall["last_block"])
        require(hi-lo+1==n and (not high or high+1==lo),"G gap")
        high=hi
        low=lo if low is None else low
        empty=Counter(r["fr"] for r in checks if lo<=int(r["block_number"])<=hi)
        require(int(overall["bad_blocks"])==sum(empty.values()),"G gas discrepancy")
        cdf = [int(v) for v in overall["ecdf_counts"].split("|")]
        require(len(event)==len(cdf) and 0<=min(cdf)<=max(cdf)<=n,"G count vector")
        ordered = [v for _,v in sorted((focus[k]["v_wei"],q) for k,q in zip(event,cdf))]
        require(sorted(ordered)==ordered,"G CDF order")
        counts.update(dict(zip(event,cdf)))
        frs = [r for r in rows if r["scope"]=="fr"]
        unique(frs,"fr")
        for k in ("blocks","v_sum_wei",*AMOUNTS):
            require(sum(int(t[k]) for t in frs)==int(overall[k]),"G totals "+k)
            totals[k]+=int(overall[k])
        for r in frs:
            fr = r["fr"]
            require(int(r["bad_blocks"])==empty[fr],"empty block by FR")
            joint[fr].update({k:int(r[k]) for k in ("blocks","v_sum_wei","bad_blocks",*AMOUNTS)})
        for r in rows:
            if r["scope"] in ("entry","remainder"):
                agg = pairs[r["fr"],"contract",r["unit"]] if r["scope"]=="entry" else other[r["fr"]]
                agg.update({k:int(r[k]) for k in ("blocks",*AMOUNTS)})
    require(high+1==event[0] and high-low+1==totals["blocks"],"G endpoint")
    require(other_pairs()==(SQL/"Gpairs.sql").read_text(),"G remainder SQL")
    raw=read_file("Gpairs")
    per_fr = defaultdict(Counter)
    for t in raw:
        key = (t["fr"],t["unit_type"],t["unit"])
        require(t["unit"]!=NULL and key not in pairs,"G unresolved or duplicate pair")
        pairs[key].update({k:int(t[k]) for k in ("blocks",*AMOUNTS)})
        per_fr[t["fr"]].update(pairs[key])
    require(set(per_fr)==set(other),"remainder FR set")
    for fr,s in other.items():
        require(all(per_fr[fr][k]==s[k] for k in AMOUNTS),"remainder mismatch "+fr)
    combined = defaultdict(Counter)
    for (fr,_,_),s in pairs.items():
        combined[fr].update(s)
    require(set(combined)<=set(joint),"pair outside FR set")
    for fr,s in joint.items():
        require(all(combined[fr][k]==s[k] for k in AMOUNTS),"FR pair total "+fr)
    frs=[dict(fee_recipient=k,**s,block_share=Fraction(s["blocks"],totals["blocks"])) for k,s in sorted(joint.items())]
    pair_rows=[dict(fee_recipient=fr,unit_type=t,unit_address=u,**s) for (fr,t,u),s in sorted(pairs.items())]
    cdfs=[dict(block_number=n,v_wei=focus[n]["v_wei"],baseline_blocks=totals["blocks"],baseline_le=counts[n],
               percentile=Fraction(100*counts[n],totals["blocks"])) for n in event]
    return frs,pair_rows,cdfs


def labels(rows,b,c):
    expected={r[k] for r in b if r["candidate"]=="true" for k in ("fee_recipient","src","dst","sender","root_to")}
    for r in c:
        expected.update(r[k] for k in ("tx_from","entry_contract","fee_recipient"))
        expected.update("0x"+a for a in r["payers"].split("|") if a!=NULL)
    require(expected=={r["address"] for r in rows},"D coverage")
    result=[]
    for a,g in sorted(grouped(rows,"address").items()):
        def distinct(key):
            return "|".join(sorted({r[key] for r in g if r[key]!=NULL}))
        result.append(dict(address=a,creation_block=distinct("block_number"),creation_tx=distinct("tx_hash"),
                           deployer=distinct("deployer"),models=distinct("model_name"),owner_key=distinct("owner_key"),
                           max_update=max([r[k] for r in g for k in ("updated_at","owner_updated") if r[k]!=NULL],default=""),
                           at_event="unconfirmed",operator="Unknown"))
    return result


def history(rows,activity,parties,coverage,entry,frs):
    creation, = [r for r in parties if r["address"]==ENTRY]
    require(int(creation["creation_block"])<=min(int(t["first_block"]) for t in activity),"H1 before creation")
    event, = [r for r in activity if r["period"]=="focus"]
    require((int(event["successful"]),int(event["blocks"]),int(event["senders"]))==
            (len(entry),len({t["block_number"] for t in entry}),len({t["sender"] for t in entry})),"H1 vs C")
    out=[]
    for period,sample in sorted(grouped(rows,"period").items()):
        groups=grouped(sample,"account")
        require(set(groups)=={SAFE,REFUND},"H2 account coverage")
        for account,group in groups.items():
            unique(group,"dt")
            lo=min(int(t["first_block"]) for t in group)
            hi=max(int(t["last_block"]) for t in group)
            row=dict(period=period,account=account,first_block=lo,last_block=hi)
            for k in ("blocks","incoming_legs","outgoing_legs","incoming_wei","outgoing_wei","direct_fr_wei","between_targets_wei"):
                row[k]=sum(int(t[k]) for t in group)
            require(row["blocks"]==hi-lo+1,"H2 header gap")
            if period=="baseline":
                require(row["blocks"]==sum(t["blocks"] for t in frs),"G vs H2")
            if period=="focus" and account==SAFE:
                require(row["incoming_wei"]==sum(t["received_wei"] for t in coverage if t["date_utc"]=="2026-12-04"),
                        "H2 vs B receipts")
            out.append(row)
    return out

def expenses():
    lines = LEDGER.read_text().split("## G3 확장 Dune API")[-1].splitlines()
    jobs = {}
    for line in lines:
        if " status (memory)" not in line or not any(k in line for k in ("QUERY_STATE_COMPLETED","QUERY_STATE_FAILED")):
            continue
        key = line.split()[1]
        eid = line.split("/execution/")[1].split("/")[0]
        def field(k):
            return line.split(k+"=")[1].split()[0] if k+"=" in line else ""
        done = "QUERY_STATE_COMPLETED" in line
        csv_lines = [s for s in lines if "/"+eid+"/results/csv" in s]
        require(len(csv_lines)==int(done),"missing exported file or duplicate")
        job = dict(query=key,execution_id=eid,submitted_at=field("submitted_at"),
                         started_at=field("execution_started_at"),ended_at=field("execution_ended_at"),
                         state="completed" if done else "failed",credits=Decimal(field("execution_cost_credits")),
                         rows=int(csv_lines[0].split("|")[4]) if done else None,
                         sha256=csv_lines[0].split("|")[5].strip().strip("`") if done else None)
        require(jobs.setdefault(eid,job)==job,"inconsistent repeated final status")
    return list(jobs.values())


def build():
    from src.ext_dune_report import report
    focus = unique(select(next(iter(split_days(load_blocks()).values())),"focus"),"block_number")
    a,b,c,d,e,f,h1,h2 = [read_file(name) for name in ("A","B","C","D","E","F","H1","H2")]
    coverage,paths=safe_rows(a,b,focus)
    entry=entry_rows(c,focus)
    parties=labels(d,b,c)
    prior=historical(e,coverage)
    event=values(f,focus)
    frs,pairs,cdfs=baseline(focus)
    flows=history(h2,h1,parties,coverage,entry,frs)
    jobs=expenses()
    tables={"coverage":coverage,"safe":paths,"entry":entry,"addresses":parties,"prior":prior,"values":event,
            "fr":frs,"pairs":pairs,"percentiles":cdfs,"flows":flows,"executions":jobs}
    files={DERIVED/("dune-"+k+".csv"):csv_bytes(rows) for k,rows in tables.items()}
    files[REPORT/"searcher-dune-results.md"]=report(tables,focus,h1,d).encode()
    return files


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify",action="store_true")
    args=parser.parse_args()
    emit(build(),args.verify)
