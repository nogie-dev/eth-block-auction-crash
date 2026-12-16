-- E. Only the 98 prior blocks without the two archived receipt regressions.
WITH blocks AS (
    SELECT number AS block_number, hash AS block_hash, miner AS fee_recipient
    FROM ethereum.blocks
    WHERE "date"=DATE '2025-10-10' AND number BETWEEN 23549919 AND 23550018 AND number NOT IN (23549963,23549975)
), logs AS (
    SELECT block_number,block_hash,tx_hash,tx_index,contract_address,topic0,topic1,topic2
    FROM ethereum.logs
    WHERE block_date=DATE '2025-10-10' AND block_number BETWEEN 23549919 AND 23550018
      AND block_number NOT IN (23549963,23549975)
      AND ((contract_address=0x87870bca3f3fd6335c3f4ce8392d69350b4fa4e2
            AND topic0=0xe413a321e8681d831f4dbccbca790d2952b56f977908e45be37335533e005286)
        OR (contract_address IN (0xc3d688b66703497daa19211eedff47f25384cdc3,0x3afdc9bca9213a35503b077a6072f3d0d5ab0840)
            AND topic0 IN (0x1547a878dc89ad3c367b6338b4be6a65a5dd74fb77ae044da1e8747ef1f4f62f,
                           0xf891b2a411b0e66a5f0a6ff1368670fefa287a13f541eb633a386a1a9cc7046b)))
), tx AS (
    SELECT l.block_number,l.block_hash,l.tx_hash,l.tx_index,b.fee_recipient,
           count_if(l.contract_address=0x87870bca3f3fd6335c3f4ce8392d69350b4fa4e2) AS aave_events,
           count_if(l.topic0=0x1547a878dc89ad3c367b6338b4be6a65a5dd74fb77ae044da1e8747ef1f4f62f) AS absorb_events,
           count_if(l.topic0=0xf891b2a411b0e66a5f0a6ff1368670fefa287a13f541eb633a386a1a9cc7046b) AS buy_events,
           count_if((l.contract_address=0x87870bca3f3fd6335c3f4ce8392d69350b4fa4e2 AND substr(l.topic1,13)=0x514910771af9ca656af840dff83e8264ecf986ca)
             OR (l.topic0=0xf891b2a411b0e66a5f0a6ff1368670fefa287a13f541eb633a386a1a9cc7046b AND substr(l.topic2,13)=0x514910771af9ca656af840dff83e8264ecf986ca)) AS link_events
    FROM logs l JOIN blocks b ON l.block_hash=b.block_hash AND l.block_number=b.block_number
    GROUP BY 1,2,3,4,5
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
    WHERE f.block_date=DATE '2025-10-10' AND f.block_number BETWEEN 23549919 AND 23550018
      AND f.block_number NOT IN (23549963,23549975)
), deposits AS (
    SELECT block_hash,tx_hash,CAST(sum(CAST(value AS decimal(38,0))) AS varchar) AS deposit_wei,
           array_join(array_sort(array_distinct(array_agg(lower(to_hex(src))))),'|') AS payers
    FROM frames
    WHERE tx_success AND success AND error IS NULL AND value>0 AND dst=fee_recipient AND src<>fee_recipient
      AND ((type='call' AND call_type='call') OR type IN ('create','suicide'))
      AND NOT any_match(failures, p -> p IS NOT NULL AND slice(trace_address,1,cardinality(p))=p)
    GROUP BY 1,2
)
SELECT b.block_number,b.block_hash,b.fee_recipient,t.tx_hash,t.tx_index,
       t.aave_events,t.absorb_events,t.buy_events,t.link_events,coalesce(d.deposit_wei,'0') AS deposit_wei
FROM blocks b LEFT JOIN tx t ON t.block_hash=b.block_hash
LEFT JOIN deposits d ON d.tx_hash=t.tx_hash AND d.block_hash=t.block_hash
ORDER BY b.block_number,t.tx_index
