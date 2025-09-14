import pandas as pd
import random
from faker import Faker
from datetime import timedelta
import os
print("Current working directory:", os.getcwd())

fake = Faker()
rows = []
N = 50000  # number of transactions to generate

gateways = ['Razorpay', 'PayU', 'Stripe', 'Paytm']
regions = ['North', 'South', 'East', 'West']
statuses = ['success', 'failed', 'pending', 'refunded']

for i in range(N):
    txn_id = f"TXN{i+1:06d}"
    txn_date = fake.date_time_between(start_date="-90d", end_date="now")
    user_id = random.randint(1, 5000)
    merchant_id = random.randint(1, 500)
    amount = round(random.uniform(10, 1000), 2)
    gateway = random.choice(gateways)
    region = random.choice(regions)
    status = random.choices(statuses, weights=[0.8, 0.15, 0.03, 0.02])[0]
    settled_at = txn_date + timedelta(hours=random.randint(1,72)) if status == "success" else None

    rows.append([
        txn_id, txn_date, user_id, merchant_id, amount, status, gateway, region, settled_at
    ])

df = pd.DataFrame(rows, columns=[
    "txn_id", "txn_date", "user_id", "merchant_id", "amount",
    "status", "gateway", "region", "settled_at"
])

#df.to_csv("data/transactions.csv", index=False)
#print("✅ transactions.csv created with", len(df), "rows")

import os

# ensure 'data' folder exists
os.makedirs("data", exist_ok=True)

# full path to save CSV
csv_path = os.path.join("data", "transactions.csv")

df.to_csv(csv_path, index=False)
print(f"✅ transactions.csv created with {len(df)} rows at {csv_path}")




