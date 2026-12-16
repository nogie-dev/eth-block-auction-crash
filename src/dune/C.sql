-- C. Top-level execution destination. All allowlisted L1 topic candidates.
-- Pair each log address with topic0 against the frozen allowlist in src.ext_dune_check.
WITH blocks AS (
    SELECT number AS block_number, hash AS block_hash, miner AS fee_recipient
    FROM ethereum.blocks
    WHERE "date"=DATE '2026-12-04' AND number BETWEEN 26559835 AND 26559934
), tx AS (
    SELECT t.block_number,t.block_hash,t.hash AS tx_hash,t."index" AS tx_index,
           t."from" AS tx_from, t."to" AS entry_contract, b.fee_recipient
    FROM ethereum.transactions t
    JOIN blocks b ON t.block_hash=b.block_hash AND t.block_number=b.block_number
    WHERE t.block_date=DATE '2026-12-04' AND t.block_number BETWEEN 26559835 AND 26559934
      AND t.success AND t."to"=0x22330d953ae5b6e67cb0251cb55fdaa0f6b00005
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
), events AS (
    SELECT l.block_hash,l.tx_hash,
           array_join(array_agg(lower(to_hex(l.contract_address)) || ':' || lower(to_hex(l.topic0))
                               ORDER BY l."index"),'|') AS event_keys
    FROM ethereum.logs l JOIN tx t ON l.tx_hash=t.tx_hash AND l.block_hash=t.block_hash
    WHERE l.block_date=DATE '2026-12-04' AND l.block_number BETWEEN 26559835 AND 26559934
      AND l.topic0 IN (
          0x1547a878dc89ad3c367b6338b4be6a65a5dd74fb77ae044da1e8747ef1f4f62f,
          0x2a1f12d996f530f89d8038aa293f9fde81cac44b6dfd6225e3358d09b78a4a37,
          0x8246cc71ab01533b5bebc672a636df812f10637ad720797319d5741d5ebb3962,
          0x85258d09e1e4ef299ff3fc11e74af99563f022d21f3f940db982229dc2a3358c,
          0xa4946ede45d0c6f06a0f5ce92c9ad3b4751452d2fe0e25010783bcab57a67e41,
          0xb137b989b9fd54b984273db8f16364f52f383aaca56076a320c1896e9fc2dad9,
          0xd5b01f148b35d6069b626af105bf8881bc2e30ee1ce3de4630903abab0ba8580,
          0xe413a321e8681d831f4dbccbca790d2952b56f977908e45be37335533e005286
      )
    GROUP BY 1,2
)
SELECT t.*,coalesce(d.deposit_wei,'0') AS deposit_wei, d.payers, e.event_keys
FROM tx t
LEFT JOIN deposits d ON d.block_hash=t.block_hash AND d.tx_hash=t.tx_hash
LEFT JOIN events e ON e.block_hash=t.block_hash AND e.tx_hash=t.tx_hash
ORDER BY t.block_number,t.tx_index
