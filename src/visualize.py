import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Connect to DB
conn = sqlite3.connect("data/transactions.db")

# 1️⃣ Daily Success Rate
daily_success = pd.read_sql_query("""
SELECT DATE(txn_date) AS day,
       COUNT(*) AS total,
       SUM(CASE WHEN status='success' THEN 1 ELSE 0 END) AS successes
FROM transactions
GROUP BY DATE(txn_date)
""", conn)

# Plot Daily Success Rate
plt.figure(figsize=(13,7))
sns.lineplot(data=daily_success, x='day', y='successes', marker='o')
plt.title("Daily Successful Transactions")
plt.xlabel("Day")
plt.ylabel("Number of Successes")
plt.xticks(rotation=80)
plt.tight_layout()
plt.show()

# 2️⃣ Top 5 Merchants by Volume
top_merchants = pd.read_sql_query("""
SELECT merchant_id, SUM(amount) AS volume
FROM transactions
WHERE status='success'
GROUP BY merchant_id
ORDER BY volume DESC
LIMIT 5
""", conn)

# Plot Top Merchants
plt.figure(figsize=(8,5))
sns.barplot(data=top_merchants, x='merchant_id', y='volume', palette='viridis')
plt.title("Top 5 Merchants by Transaction Volume")
plt.xlabel("Merchant ID")
plt.ylabel("Total Volume")
plt.show()

# 3️⃣ Failed Transactions by Gateway
failed_txns = pd.read_sql_query("""
SELECT gateway, COUNT(*) AS failed
FROM transactions
WHERE status='failed'
GROUP BY gateway
""", conn)

# Plot Failed Transactions by Gateway
plt.figure(figsize=(8,5))
sns.barplot(data=failed_txns, x='gateway', y='failed', palette='rocket')
plt.title("Failed Transactions by Gateway")
plt.xlabel("Gateway")
plt.ylabel("Number of Failures")
plt.show()

conn.close()
