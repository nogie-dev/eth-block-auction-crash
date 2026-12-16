-- H1. Execution destination's transaction history, starting at the deployment in D.
WITH t AS (
    SELECT block_number,block_time,block_date,hash,"from" AS sender,success,
           IF(block_time<TIMESTAMP '2026-12-04 22:38:49','prior','focus') AS period
    FROM ethereum.transactions
    WHERE block_date BETWEEN DATE '2026-11-23' AND DATE '2026-12-04'
      AND block_number>=26479584 AND block_time<TIMESTAMP '2026-12-04 22:58:49'
      AND "to"=0x22330d953ae5b6e67cb0251cb55fdaa0f6b00005
)
SELECT period,block_date,min(block_number) AS first_block,max(block_number) AS last_block,
       min(block_time) AS first_time,max(block_time) AS last_time,
       count(*) AS transactions,count_if(success) AS successful,count(DISTINCT sender) AS senders,
       count(DISTINCT block_number) AS blocks
FROM t GROUP BY 1,2 ORDER BY block_date,first_block
