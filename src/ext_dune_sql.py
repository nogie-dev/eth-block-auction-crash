"""Construct the public G baseline query from the frozen inputs, without any network operations."""
from datetime import datetime, timedelta

from src.ext_dune import SQL
from src.ext_figures import table
from src.g3_windows import select, split_days, load_blocks

# Half-open 28-day interval ending at the left edge of the event focus window.
START = datetime(2026, 11, 6, 22, 38, 49)
END = START + timedelta(days=28)


def g_sql(start,end):
    units = table("searcher-contract-metrics")
    if any(r["unit_type"]!="contract" or r["unit_address"]!=r["entry_contract"] for r in units):
        raise ValueError("G assumes the event units are all top-level destinations")
    keys = ",\n        ".join(sorted(r["unit_address"] for r in units))
    focus = select(next(iter(split_days(load_blocks()).values())), "focus")
    thresholds = ",\n        ".join("count_if(amount <= DECIMAL '"+str(r["v_wei"])+"')"
                                      for r in sorted(focus,key=lambda b:b["block_number"]))
    stamp = f">= TIMESTAMP '{start}' AND "
    day = f"BETWEEN DATE '{start.date()}' AND DATE '{end.date()}'"
    return f"""-- Canonical block values and positive direct ETH receipts. No transaction-level exports.
-- entry = event L1 execution address, remainder = every other destination including creates.
-- Counts for the ECDF are in ascending event block-number order, including ties.
WITH b AS (
    SELECT number AS n,hash AS bh,miner AS fr,gas_used,base_fee_per_gas AS base
    FROM ethereum.blocks
    WHERE "date" {day} AND time {stamp}time < TIMESTAMP '{end}'
), tr AS (
    SELECT f.block_hash,f.tx_hash,f.trace_address,f.success,f.error,f.value,
           IF(f.type='suicide',coalesce(f.address,f."from"),f."from") AS src,b.fr
    FROM ethereum.traces f JOIN b ON f.block_hash=b.bh
    WHERE f.block_date {day} AND f.block_time {stamp}f.block_time < TIMESTAMP '{end}'
      AND f.tx_success AND (NOT coalesce(f.success,false) OR f.error IS NOT NULL OR
            (f.value>0 AND ((f.type='call' AND f.call_type='call') OR f.type IN ('create','suicide'))
             AND (CASE WHEN f.type='suicide' THEN coalesce(f.refund_address,f."to")
                       WHEN f.type='create' THEN f.address ELSE f."to" END)=b.fr))
), paths AS (
    SELECT *,array_agg(IF(success AND error IS NULL,NULL,trace_address))
             OVER (PARTITION BY block_hash,tx_hash) AS failures
    FROM tr
), dep AS (
    SELECT block_hash,tx_hash,sum(CAST(value AS decimal(38,0))) AS wei
    FROM paths
    WHERE success AND error IS NULL AND src<>fr
      AND NOT any_match(failures,p -> p IS NOT NULL AND slice(trace_address,1,cardinality(p))=p)
    GROUP BY 1,2
), payments AS (
    SELECT b.n,b.fr,b.gas_used AS block_gas,t.gas_used AS tx_gas,
           CAST(t.gas_used AS decimal(38,0))*(t.gas_price-b.base) AS priority,
           d.wei,IF(d.wei>0 AND t."to" IN (
        {keys}
    ),t."to") AS unit
    FROM b LEFT JOIN ethereum.transactions t
      ON b.bh=t.block_hash AND t.block_date {day}
      AND t.block_time {stamp}t.block_time < TIMESTAMP '{end}'
    LEFT JOIN dep d ON d.block_hash=t.block_hash AND d.tx_hash=t.hash
), block_units AS (
    SELECT n,fr,unit,grouping(unit) AS whole,
           count(wei) AS paid_tx,coalesce(sum(wei),0) AS direct,
           coalesce(sum(wei),0)+coalesce(sum(IF(grouping_flag=1,priority,0)),0) AS with_tip,
           coalesce(sum(wei),0)+coalesce(sum(priority),0) AS amount,
           coalesce(sum(tx_gas),0)<>max(block_gas) OR count_if(priority IS NULL OR priority<0)>0 AS bad
    FROM (SELECT *,IF(wei>0,1,0) AS grouping_flag FROM payments)
    GROUP BY GROUPING SETS ((n,fr),(n,fr,unit))
), summary AS (
    SELECT grouping(fr) AS all_fr,fr,whole,unit,min(n) AS first_block,max(n) AS last_block,
           count(*) AS blocks,sum(paid_tx) AS deposit_tx,sum(direct) AS dep_wei,sum(with_tip) AS dep_plus_tip_wei,
           sum(amount) AS v_sum_wei,count_if(bad) AS bad_blocks,
           min(amount) AS v_min_wei,max(amount) AS v_max_wei,
           IF(grouping(fr)=1 AND whole=1,array_join(ARRAY[
        {thresholds}
           ],'|')) AS ecdf_counts
    FROM block_units
    WHERE whole=1 OR paid_tx>0
    GROUP BY GROUPING SETS ((fr,whole,unit),(whole,unit))
)
SELECT CASE WHEN all_fr=1 THEN 'all' WHEN whole=1 THEN 'fr'
            WHEN unit IS NULL THEN 'remainder' ELSE 'entry' END AS scope,
       fr,unit,first_block,last_block,blocks,deposit_tx,
       CAST(dep_wei AS varchar) AS dep_wei,CAST(dep_plus_tip_wei AS varchar) AS dep_plus_tip_wei,
       IF(whole=1,CAST(v_sum_wei AS varchar)) AS v_sum_wei,IF(whole=1,bad_blocks) AS bad_blocks,
       IF(whole=1,CAST(v_min_wei AS varchar)) AS v_min_wei,IF(whole=1,CAST(v_max_wei AS varchar)) AS v_max_wei,
       ecdf_counts
FROM summary WHERE all_fr=0 OR whole=1 ORDER BY 1,2,3
"""


def write_g(name, start, end):
    path = SQL/(name+".sql")
    with path.open("x") as f:
        f.write(g_sql(start,end))


def other_pairs():
    """Resolve G's remainder separately. Use the same units as ext_evidence.payment_evidence."""
    from src.g3_flows import rules
    base = g_sql(START,END)
    contracts = base.split('d.wei>0 AND t."to" IN (')[1].split('),t."to"')[0]
    addresses = ",\n        ".join(sorted({a.decode() for a,t in rules()}))
    head = base[base.index("WITH b AS ("):base.index("), dep AS (")]
    head = head.replace("f.value,", "f.value,f.type,f.address,").replace(
        "AND f.tx_success AND (", "AND f.tx_success AND ((f.type='create' AND cardinality(f.trace_address)=0) OR ")
    return f"""-- Remaining positive payment pairs outside the 84 destinations in G1a/G2.
-- Include only successful ETH legs to FR, plus the creation address of a top-level create.
{head}), dep AS (
    SELECT block_hash,tx_hash,
           max(IF(type='create' AND cardinality(trace_address)=0,address)) AS created,
           sum(IF(type='create' AND cardinality(trace_address)=0 AND address<>fr,
                  DECIMAL '0',CAST(value AS decimal(38,0)))) AS wei
    FROM paths
    WHERE success AND error IS NULL AND src<>fr
      AND NOT any_match(failures,p -> p IS NOT NULL AND slice(trace_address,1,cardinality(p))=p)
    GROUP BY 1,2
), relevant AS (
    SELECT b.fr,b.n,t."from" AS sender,t."to" AS entry,d.created,d.wei,
           CAST(t.gas_used AS decimal(38,0))*(t.gas_price-b.base) AS priority,
           t."to" IN (
        {addresses}
           ) AS is_direct
    FROM dep d JOIN b ON d.block_hash=b.bh
    JOIN ethereum.transactions t ON t.block_hash=d.block_hash AND t.hash=d.tx_hash
    WHERE d.wei>0 AND t.block_date BETWEEN DATE '2026-11-06' AND DATE '2026-12-04'
      AND t.block_time>=TIMESTAMP '{START}' AND t.block_time<TIMESTAMP '{END}'
      AND (t."to" IS NULL OR t."to" NOT IN ({contracts}))
)
SELECT fr,CASE WHEN entry IS NULL THEN 'create' WHEN is_direct THEN 'direct' ELSE 'contract' END AS unit_type,
       CASE WHEN entry IS NULL THEN created WHEN is_direct THEN sender ELSE entry END AS unit,
       count(*) AS deposit_tx,count(DISTINCT n) AS blocks,CAST(sum(wei) AS varchar) AS dep_wei,
       CAST(sum(wei+priority) AS varchar) AS dep_plus_tip_wei
FROM relevant GROUP BY 1,2,3 ORDER BY 1,2,3
"""
