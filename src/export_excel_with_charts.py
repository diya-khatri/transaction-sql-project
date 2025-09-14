import sqlite3
import pandas as pd
from openpyxl import load_workbook
from openpyxl.chart import LineChart, BarChart, Reference

# Connect to DB
conn = sqlite3.connect("data/transactions.db")

# 1️⃣ Query data
daily_success = pd.read_sql_query("""
SELECT DATE(txn_date) AS day,
       COUNT(*) AS total,
       SUM(CASE WHEN status='success' THEN 1 ELSE 0 END) AS successes,
       ROUND(100.0 * SUM(CASE WHEN status='success' THEN 1 ELSE 0 END)/COUNT(*), 2) AS success_rate
FROM transactions
GROUP BY DATE(txn_date)
""", conn)

top_merchants = pd.read_sql_query("""
SELECT merchant_id, SUM(amount) AS volume
FROM transactions
WHERE status='success'
GROUP BY merchant_id
ORDER BY volume DESC
LIMIT 5
""", conn)

failed_txns = pd.read_sql_query("""
SELECT gateway, COUNT(*) AS failed
FROM transactions
WHERE status='failed'
GROUP BY gateway
""", conn)

conn.close()

# 2️⃣ Write data to Excel
excel_path = "data/transaction_report_charts.xlsx"
with pd.ExcelWriter(excel_path, engine='openpyxl') as writer:
    daily_success.to_excel(writer, sheet_name="Daily Success Rate", index=False)
    top_merchants.to_excel(writer, sheet_name="Top Merchants", index=False)
    failed_txns.to_excel(writer, sheet_name="Failed Transactions", index=False)

# 3️⃣ Load workbook to add charts
wb = load_workbook(excel_path)

# --- Daily Success Line Chart ---
ws1 = wb["Daily Success Rate"]
chart1 = LineChart()
chart1.title = "Daily Successful Transactions"
chart1.style = 10
chart1.y_axis.title = "Number of Successes"
chart1.x_axis.title = "Day"

data = Reference(ws1, min_col=3, min_row=1, max_row=ws1.max_row, max_col=3)  # successes column
cats = Reference(ws1, min_col=1, min_row=2, max_row=ws1.max_row)  # day column
chart1.add_data(data, titles_from_data=True)
chart1.set_categories(cats)
ws1.add_chart(chart1, "F2")  # place chart starting at cell F2

# --- Top Merchants Bar Chart ---
ws2 = wb["Top Merchants"]
chart2 = BarChart()
chart2.title = "Top 5 Merchants by Volume"
chart2.style = 11
chart2.y_axis.title = "Volume"
chart2.x_axis.title = "Merchant ID"

data = Reference(ws2, min_col=2, min_row=1, max_row=ws2.max_row, max_col=2)  # volume column
cats = Reference(ws2, min_col=1, min_row=2, max_row=ws2.max_row)  # merchant_id column
chart2.add_data(data, titles_from_data=True)
chart2.set_categories(cats)
ws2.add_chart(chart2, "D2")

# --- Failed Transactions Bar Chart ---
ws3 = wb["Failed Transactions"]
chart3 = BarChart()
chart3.title = "Failed Transactions by Gateway"
chart3.style = 12
chart3.y_axis.title = "Failures"
chart3.x_axis.title = "Gateway"

data = Reference(ws3, min_col=2, min_row=1, max_row=ws3.max_row, max_col=2)  # failed column
cats = Reference(ws3, min_col=1, min_row=2, max_row=ws3.max_row)  # gateway column
chart3.add_data(data, titles_from_data=True)
chart3.set_categories(cats)
ws3.add_chart(chart3, "D2")

# 4️⃣ Save workbook
wb.save(excel_path)
print(f"✅ Excel report with charts saved at {excel_path}")
