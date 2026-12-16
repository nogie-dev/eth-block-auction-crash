-- Inspect every G guard flag: a left join also flags genuinely empty canonical blocks.
WITH b AS (
    SELECT number AS n,hash,miner AS fr,gas_used,base_fee_per_gas AS base
    FROM ethereum.blocks
    WHERE "date" BETWEEN DATE '2026-11-06' AND DATE '2026-12-04'
      AND time>=TIMESTAMP '2026-11-06 22:38:49' AND time<TIMESTAMP '2026-12-04 22:38:49'
)
SELECT b.n AS block_number,b.hash AS block_hash,b.fr,b.gas_used,count(t.hash) AS tx_count,
       coalesce(sum(t.gas_used),0) AS tx_gas,
       count_if(t.hash IS NOT NULL AND (t.gas_price IS NULL OR t.gas_price<b.base OR t.gas_used IS NULL)) AS bad_tx
FROM b LEFT JOIN ethereum.transactions t ON t.block_hash=b.hash
  AND t.block_date BETWEEN DATE '2026-11-06' AND DATE '2026-12-04'
  AND t.block_time>=TIMESTAMP '2026-11-06 22:38:49' AND t.block_time<TIMESTAMP '2026-12-04 22:38:49'
GROUP BY 1,2,3,4
HAVING count(t.hash)=0 OR coalesce(sum(t.gas_used),0)<>b.gas_used
   OR count_if(t.hash IS NOT NULL AND (t.gas_price IS NULL OR t.gas_price<b.base OR t.gas_used IS NULL))>0
ORDER BY 1
