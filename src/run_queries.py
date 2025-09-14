import sqlite3
import pandas as pd

# Connect to DB
conn = sqlite3.connect("data/transactions.db")

# 1️⃣ Daily success rate
daily_success = pd.read_sql_query("""
SELECT DATE(txn_date) AS day,
       COUNT(*) AS total,
       SUM(CASE WHEN status='success' THEN 1 ELSE 0 END) AS successes,
       ROUND(100.0 * SUM(CASE WHEN status='success' THEN 1 ELSE 0 END)/COUNT(*), 2) AS success_rate
FROM transactions
GROUP BY DATE(txn_date)
LIMIT 10;
""", conn)
print("Daily Success Rate:\n", daily_success.to_string(index=False))

# 2️⃣ Top merchants
top_merchants = pd.read_sql_query("""
SELECT merchant_id, SUM(amount) AS volume
FROM transactions
WHERE status='success'
GROUP BY merchant_id
ORDER BY volume DESC
LIMIT 5;
""", conn)
print("\nTop Merchants:\n", top_merchants.to_string(index=False))

# 3️⃣ Failed transactions by gateway & region
failed_txns = pd.read_sql_query("""
SELECT gateway, region, COUNT(*) AS failed
FROM transactions
WHERE status='failed'
GROUP BY gateway, region
ORDER BY failed DESC
LIMIT 10;
""", conn)
print("\nFailed Transactions by Gateway & Region:\n", failed_txns.to_string(index=False))

conn.close()
