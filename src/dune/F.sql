-- F. All canonical event blocks. Aggregate successful external and internal ETH once by tx.
WITH blocks AS (
    SELECT number AS block_number,hash AS block_hash,miner AS fee_recipient,gas_used,base_fee_per_gas
    FROM ethereum.blocks
    WHERE "date"=DATE '2026-12-04' AND number BETWEEN 26559835 AND 26559934
), tx AS (
    SELECT t.block_hash,t.hash AS tx_hash,b.fee_recipient,t.gas_used,
           CAST(t.gas_used AS decimal(38,0))*(t.gas_price-b.base_fee_per_gas) AS priority_wei
    FROM ethereum.transactions t JOIN blocks b ON t.block_hash=b.block_hash
    WHERE t.block_date=DATE '2026-12-04' AND t.block_number BETWEEN 26559835 AND 26559934
), frames AS (
    SELECT f.block_hash, f.tx_hash, f.trace_address, f."from" AS caller, f.type, f.call_type,
           f.value, f.success, f.tx_success, f.error,
           CASE WHEN f.type='suicide' THEN coalesce(f.refund_address,f."to")
                WHEN f.type='create' THEN f.address ELSE f."to" END AS dst,
           IF(f.type='suicide',coalesce(f.address,f."from"),f."from") AS src,
           t.fee_recipient,
           array_agg(IF(f.success AND f.error IS NULL,NULL,f.trace_address))
             OVER (PARTITION BY f.block_hash,f.tx_hash) AS failures
    FROM ethereum.traces f JOIN tx t ON f.block_hash=t.block_hash AND f.tx_hash=t.tx_hash
    WHERE f.block_date=DATE '2026-12-04' AND f.block_number BETWEEN 26559835 AND 26559934
), deposits AS (
    SELECT block_hash,tx_hash,CAST(sum(CAST(value AS decimal(38,0))) AS varchar) AS deposit_wei,
           array_join(array_sort(array_distinct(array_agg(lower(to_hex(src))))),'|') AS payers
    FROM frames
    WHERE tx_success AND success AND error IS NULL AND value>0 AND dst=fee_recipient AND src<>fee_recipient
      AND ((type='call' AND call_type='call') OR type IN ('create','suicide'))
      AND NOT any_match(failures, p -> p IS NOT NULL AND slice(trace_address,1,cardinality(p))=p)
    GROUP BY 1,2
), totals AS (
    SELECT t.block_hash,count(*) AS transactions,sum(t.gas_used) AS tx_gas,
           sum(t.priority_wei) AS p_wei,count_if(t.priority_wei<0 OR t.priority_wei IS NULL) AS bad_price,
           count(d.tx_hash) AS dep_tx_count,coalesce(sum(CAST(d.deposit_wei AS decimal(38,0))),0) AS dep_wei
    FROM tx t LEFT JOIN deposits d ON d.block_hash=t.block_hash AND d.tx_hash=t.tx_hash
    GROUP BY 1
)
SELECT b.block_number,b.block_hash,b.fee_recipient,b.base_fee_per_gas,b.gas_used,s.tx_gas,s.transactions,
       s.bad_price,s.dep_tx_count,CAST(s.dep_wei AS varchar) AS dep_wei,CAST(s.p_wei AS varchar) AS p_wei,
       CAST(s.dep_wei+s.p_wei AS varchar) AS v_wei
FROM blocks b LEFT JOIN totals s ON b.block_hash=s.block_hash ORDER BY b.block_number
