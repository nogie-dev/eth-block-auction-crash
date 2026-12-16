-- B. Archived prior and event blocks. Only Safe candidate trees and block coverage.
WITH blocks AS (
    SELECT number AS block_number, hash AS block_hash, miner AS fee_recipient, gas_used
    FROM ethereum.blocks
    WHERE ("date" = DATE '2025-10-10' AND number BETWEEN 23549919 AND 23549999)
        OR ("date" = DATE '2026-12-04' AND number BETWEEN 26559835 AND 26559934)
), tx AS (
    SELECT block_number, block_hash, hash AS tx_hash, "index" AS tx_index,
           "from" AS sender, "to" AS root_to, value AS root_wei, success AS tx_ok, gas_used
    FROM ethereum.transactions
    WHERE (block_date = DATE '2025-10-10' AND block_number BETWEEN 23549919 AND 23549999)
        OR (block_date = DATE '2026-12-04' AND block_number BETWEEN 26559835 AND 26559934)
), frames AS (
    SELECT block_number, block_hash, tx_hash, trace_address, sub_traces, type AS trace_kind,
           call_type, success AS trace_ok, tx_success, error AS trace_error, value AS amount_wei,
           IF(type = 'suicide', coalesce(address, "from"), "from") AS src,
           CASE WHEN type = 'suicide' THEN coalesce(refund_address, "to")
                WHEN type = 'create' THEN address ELSE "to" END AS dst
    FROM ethereum.traces
    WHERE tx_hash IS NOT NULL AND ((block_date = DATE '2025-10-10' AND block_number BETWEEN 23549919 AND 23549999)
        OR (block_date = DATE '2026-12-04' AND block_number BETWEEN 26559835 AND 26559934))
), marked AS (
    SELECT *, bool_or(dst = 0x149b41b1e4c00b5f9aa34b14fd9f84cfd2f014e5 AND amount_wei > 0)
                  OVER (PARTITION BY block_hash, tx_hash) AS candidate
    FROM frames
), coverage AS (
    SELECT block_number, block_hash, count(*) AS trace_count,
           count_if(cardinality(trace_address) = 0) AS root_count,
           sum(sub_traces) AS children
    FROM frames GROUP BY 1,2
), counts AS (
    SELECT block_number, block_hash, count(*) AS transactions, count_if(tx_ok) AS successful,
           sum(gas_used) AS tx_gas
    FROM tx GROUP BY 1,2
), details AS (
    SELECT t.block_number, t.block_hash, t.tx_hash, t.tx_index, t.sender, t.root_to,
           CAST(t.root_wei AS varchar) AS root_wei, t.tx_ok,
           IF(cardinality(m.trace_address)=0, 'root', array_join(m.trace_address,'_')) AS trace_path,
           m.trace_kind, m.call_type, m.trace_ok, m.tx_success, m.trace_error, m.src, m.dst,
           CAST(m.amount_wei AS varchar) AS amount_wei, m.candidate
    FROM tx t JOIN marked m ON m.block_number=t.block_number AND m.block_hash=t.block_hash AND m.tx_hash=t.tx_hash
    WHERE m.candidate
)
SELECT b.block_number, b.block_hash, b.fee_recipient, b.gas_used, c.tx_gas,
       c.transactions, c.successful, f.trace_count, f.root_count, f.children,
       d.tx_hash, d.tx_index, d.sender, d.root_to, d.root_wei, d.tx_ok,
       d.trace_path, d.trace_kind, d.call_type, d.trace_ok, d.tx_success,
       d.trace_error, d.src, d.dst, d.amount_wei, d.candidate
FROM blocks b
LEFT JOIN counts c ON c.block_number=b.block_number AND c.block_hash=b.block_hash
LEFT JOIN coverage f ON f.block_number=b.block_number AND f.block_hash=b.block_hash
LEFT JOIN details d ON d.block_number=b.block_number AND d.block_hash=b.block_hash
ORDER BY b.block_number, d.tx_index, d.trace_path
