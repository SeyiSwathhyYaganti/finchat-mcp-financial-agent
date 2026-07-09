import sqlite3
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "database" / "finchat.db"


def query_transactions(category=None, start_date=None, end_date=None):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    query = "SELECT date, merchant, category, amount FROM transactions WHERE 1=1"
    params = []

    if category:
        query += " AND category = ?"
        params.append(category)

    if start_date:
        query += " AND date >= ?"
        params.append(start_date)

    if end_date:
        query += " AND date <= ?"
        params.append(end_date)

    cursor.execute(query, params)
    rows = cursor.fetchall()

    conn.close()

    total = sum(row[3] for row in rows)

    return {
        "count": len(rows),
        "total_amount": round(total, 2),
        "transactions": rows[:10]  # preview only
    }


if __name__ == "__main__":
    result = query_transactions(category="groceries")
    print(result)