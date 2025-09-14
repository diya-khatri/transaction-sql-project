-- 1️⃣ Daily success rate
SELECT DATE(txn_date) AS day,
       COUNT(*) AS total,
       SUM(CASE WHEN status='success' THEN 1 ELSE 0 END) AS successes,
       ROUND(100.0 * SUM(CASE WHEN status='success' THEN 1 ELSE 0 END)/COUNT(*), 2) AS success_rate
FROM transactions
GROUP BY DATE(txn_date)
LIMIT 10;

-- 2️⃣ Top merchants by transaction volume
SELECT merchant_id, SUM(amount) AS volume
FROM transactions
WHERE status='success'
GROUP BY merchant_id
ORDER BY volume DESC
LIMIT 5;

-- 3️⃣ Failed transactions by gateway and region
SELECT gateway, region, COUNT(*) AS failed
FROM transactions
WHERE status='failed'
GROUP BY gateway, region
ORDER BY failed DESC
LIMIT 10;
