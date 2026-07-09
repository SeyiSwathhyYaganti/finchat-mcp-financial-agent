import csv
import sqlite3
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "database" / "finchat.db"
CSV_PATH = BASE_DIR / "data" / "sample" / "transactions.csv"

VALID_CATEGORIES = {
    "income",
    "groceries",
    "rent",
    "utilities",
    "restaurants",
    "shopping",
    "transport",
    "subscriptions",
    "healthcare",
    "entertainment",
}


def _ensure_table(conn: sqlite3.Connection) -> None:
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS transactions (
            date TEXT,
            merchant TEXT,
            category TEXT,
            amount REAL
        )
        """
    )


def _validate_transaction(txn: dict) -> dict:
    required = {"date", "merchant", "category", "amount"}
    missing = required - txn.keys()
    if missing:
        raise ValueError(f"Missing fields: {', '.join(sorted(missing))}")

    date = str(txn["date"]).strip()
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError as exc:
        raise ValueError("date must be in YYYY-MM-DD format") from exc

    merchant = str(txn["merchant"]).strip()
    if not merchant:
        raise ValueError("merchant cannot be empty")

    category = str(txn["category"]).strip().lower()
    if category not in VALID_CATEGORIES:
        raise ValueError(
            f"category must be one of: {', '.join(sorted(VALID_CATEGORIES))}"
        )

    try:
        amount = round(float(txn["amount"]), 2)
    except (TypeError, ValueError) as exc:
        raise ValueError("amount must be a number") from exc

    if category == "income" and amount < 0:
        amount = abs(amount)
    elif category != "income" and amount > 0:
        amount = -abs(amount)

    return {
        "date": date,
        "merchant": merchant,
        "category": category,
        "amount": amount,
    }


def add_transactions(transactions: list[dict]) -> dict:
    if not transactions:
        raise ValueError("At least one transaction is required")

    validated = [_validate_transaction(txn) for txn in transactions]

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    CSV_PATH.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    _ensure_table(conn)
    cursor = conn.cursor()

    cursor.executemany(
        "INSERT INTO transactions (date, merchant, category, amount) VALUES (?, ?, ?, ?)",
        [
            (txn["date"], txn["merchant"], txn["category"], txn["amount"])
            for txn in validated
        ],
    )

    total = cursor.execute("SELECT COUNT(*) FROM transactions").fetchone()[0]
    conn.commit()
    conn.close()

    write_header = not CSV_PATH.exists() or CSV_PATH.stat().st_size == 0
    with CSV_PATH.open("a", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(
            csv_file, fieldnames=["date", "merchant", "category", "amount"]
        )
        if write_header:
            writer.writeheader()
        writer.writerows(validated)

    return {
        "added": len(validated),
        "transactions": validated,
        "total_in_db": total,
    }


if __name__ == "__main__":
    result = add_transactions(
        [
            {
                "date": "2025-07-01",
                "merchant": "Starbucks",
                "category": "restaurants",
                "amount": -5.75,
            }
        ]
    )
    print(result)
