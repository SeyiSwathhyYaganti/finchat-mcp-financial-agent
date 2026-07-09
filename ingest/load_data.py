from pathlib import Path
import pandas as pd
import sqlite3

# -----------------------------
# Paths
# -----------------------------
BASE_DIR = Path(__file__).resolve().parent.parent

csv_path = BASE_DIR / "data" / "sample" / "transactions.csv"
db_path = BASE_DIR / "database" / "finchat.db"

db_path.parent.mkdir(parents=True, exist_ok=True)

# -----------------------------
# Load CSV
# -----------------------------
df = pd.read_csv(csv_path)

# -----------------------------
# Create SQLite DB
# -----------------------------
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Drop table if exists (for clean reruns)
cursor.execute("DROP TABLE IF EXISTS transactions")

# Create table
cursor.execute("""
CREATE TABLE transactions (
    date TEXT,
    merchant TEXT,
    category TEXT,
    amount REAL
)
""")

# Insert data
df.to_sql("transactions", conn, if_exists="append", index=False)

conn.commit()
conn.close()

print("Loaded transactions into SQLite 🚀")