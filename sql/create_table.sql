CREATE TABLE IF NOT EXISTS transactions (
  txn_id TEXT PRIMARY KEY,
  txn_date TEXT,
  user_id INTEGER,
  merchant_id INTEGER,
  amount REAL,
  status TEXT,
  gateway TEXT,
  region TEXT,
  settled_at TEXT
);