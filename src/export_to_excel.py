import sqlite3
import pandas as pd

# Connect to DB
conn = sqlite3.connect("data/transactions.db")

# 1️⃣ Daily Success Rate
daily_success = pd.read_sql_query("""
SELECT DATE(txn_date) AS day,
       COUNT(*) AS total,
       SUM(CASE WHEN status='success' THEN 1 ELSE 0 END) AS successes,
       ROUND(100.0 * SUM(CASE WHEN status='success' THEN 1 ELSE 0 END)/COUNT(*), 2) AS success_rate
FROM transactions
GROUP BY DATE(txn_date)
""", conn)

# 2️⃣ Top Merchants
top_merchants = pd.read_sql_query("""
SELECT merchant_id, SUM(amount) AS volume
FROM transactions
WHERE status='success'
GROUP BY merchant_id
ORDER BY volume DESC
LIMIT 5
""", conn)

# 3️⃣ Failed Transactions by Gateway
failed_txns = pd.read_sql_query("""
SELECT gateway, COUNT(*) AS failed
FROM transactions
WHERE status='failed'
GROUP BY gateway
""", conn)

# Export to Excel
with pd.ExcelWriter("data/transaction_report.xlsx") as writer:
    daily_success.to_excel(writer, sheet_name="Daily Success Rate", index=False)
    top_merchants.to_excel(writer, sheet_name="Top Merchants", index=False)
    failed_txns.to_excel(writer, sheet_name="Failed Transactions", index=False)

print("✅ All data exported to data/transaction_report.xlsx")

conn.close()
