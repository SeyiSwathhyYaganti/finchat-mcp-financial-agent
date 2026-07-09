import sqlite3
from pathlib import Path

db_path = Path("database/finchat.db")

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

cursor.execute("""
SELECT category, SUM(amount)
FROM transactions
GROUP BY category
""")

print(cursor.fetchall())

conn.close()