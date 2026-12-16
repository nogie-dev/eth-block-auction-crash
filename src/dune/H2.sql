-- H2. ETH legs at each named address. Do not add legs across addresses.
-- Prior event day, 28-day pre-focus baseline, then event focus. These are NOT annual totals.
WITH targets(account) AS (VALUES
    (0x149b41b1e4c00b5f9aa34b14fd9f84cfd2f014e5),
    (0x62a29205f7ff00f4233d9779c210150787638e7f)
), blocks AS (
    SELECT hash AS bh,number AS n,"date" AS dt,miner AS fr,
           CASE WHEN "date"=DATE '2025-10-10' THEN 'prior_day'
                WHEN time<TIMESTAMP '2026-12-04 22:38:49' THEN 'baseline' ELSE 'focus' END AS period
    FROM ethereum.blocks
    WHERE "date"=DATE '2025-10-10' OR ("date" BETWEEN DATE '2026-11-06' AND DATE '2026-12-04'
      AND time>=TIMESTAMP '2026-11-06 22:38:49' AND time<TIMESTAMP '2026-12-04 22:58:49')
), frames AS (
    SELECT block_hash,tx_hash,trace_address,type,call_type,value,success,error,
           IF(type='suicide',coalesce(address,"from"),"from") AS src,
           CASE WHEN type='suicide' THEN coalesce(refund_address,"to")
                WHEN type='create' THEN address ELSE "to" END AS dst
    FROM ethereum.traces
    WHERE (block_date=DATE '2025-10-10' OR (block_date BETWEEN DATE '2026-11-06' AND DATE '2026-12-04'
      AND block_time>=TIMESTAMP '2026-11-06 22:38:49' AND block_time<TIMESTAMP '2026-12-04 22:58:49'))
      AND tx_success AND tx_hash IS NOT NULL
), candidates AS (
    SELECT *,array_agg(IF(success AND error IS NULL,NULL,trace_address))
                  OVER (PARTITION BY block_hash,tx_hash) AS failures
    FROM frames
    WHERE NOT coalesce(success,false) OR error IS NOT NULL OR
          (value>0 AND ((type='call' AND call_type='call') OR type IN ('create','suicide'))
           AND (src IN (0x149b41b1e4c00b5f9aa34b14fd9f84cfd2f014e5,0x62a29205f7ff00f4233d9779c210150787638e7f) OR dst IN (0x149b41b1e4c00b5f9aa34b14fd9f84cfd2f014e5,0x62a29205f7ff00f4233d9779c210150787638e7f)))
), legs AS (
    SELECT block_hash,tx_hash,src,dst,CAST(value AS decimal(38,0)) AS wei
    FROM candidates
    WHERE success AND error IS NULL AND src<>dst
      AND NOT any_match(failures,p -> p IS NOT NULL AND slice(trace_address,1,cardinality(p))=p)
)
SELECT b.period,b.dt,t.account,min(b.n) AS first_block,max(b.n) AS last_block,
       count(DISTINCT b.n) AS blocks,
       count_if(l.dst=t.account) AS incoming_legs,count_if(l.src=t.account) AS outgoing_legs,
       CAST(sum(IF(l.dst=t.account,l.wei,0)) AS varchar) AS incoming_wei,
       CAST(sum(IF(l.src=t.account,l.wei,0)) AS varchar) AS outgoing_wei,
       CAST(sum(IF(l.dst=t.account AND l.src=b.fr,l.wei,0)) AS varchar) AS direct_fr_wei,
       CAST(sum(IF(l.src=t.account AND l.dst IN (0x149b41b1e4c00b5f9aa34b14fd9f84cfd2f014e5,0x62a29205f7ff00f4233d9779c210150787638e7f),l.wei,0)) AS varchar) AS between_targets_wei
FROM blocks b CROSS JOIN targets t LEFT JOIN legs l ON b.bh=l.block_hash
GROUP BY 1,2,3 ORDER BY first_block,t.account
