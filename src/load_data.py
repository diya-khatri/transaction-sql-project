import pandas as pd
import sqlite3
import os

# CSV path
csv_path = os.path.join("data", "transactions.csv")
df = pd.read_csv(csv_path)

# Connect to SQLite database (creates file if not exists)
db_path = os.path.join("data", "transactions.db")
conn = sqlite3.connect(db_path)

# Create table
with open("sql/create_table.sql", "r") as f:
    conn.executescript(f.read())

# Load CSV into table
df.to_sql("transactions", conn, if_exists="replace", index=False)

print(f"✅ Loaded {len(df)} rows into SQLite DB at {db_path}")
conn.close()
