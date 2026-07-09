from pathlib import Path
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

BASE_DIR = Path(__file__).resolve().parent.parent

np.random.seed(42)
random.seed(42)

# -----------------------------
# CONFIG
# -----------------------------
NUM_TXNS = 500
START_DATE = datetime(2025, 1, 1)

categories = [
    "income",
    "groceries",
    "rent",
    "utilities",
    "restaurants",
    "shopping",
    "transport",
    "subscriptions",
    "healthcare",
    "entertainment"
]

merchants = {
    "groceries": ["Whole Foods", "Trader Joe's", "Kroger", "Walmart"],
    "restaurants": ["Chipotle", "McDonald's", "Starbucks", "Panera"],
    "shopping": ["Amazon", "Target", "Best Buy"],
    "transport": ["Uber", "Shell", "Chevron"],
    "subscriptions": ["Netflix", "Spotify", "Hulu"],
    "utilities": ["Comcast", "Georgia Power"],
    "healthcare": ["CVS", "Walgreens"],
    "entertainment": ["AMC Theaters", "Steam"]
}

data = []

for i in range(NUM_TXNS):
    date = START_DATE + timedelta(days=random.randint(0, 180))

    category = random.choices(
        categories,
        weights=[10, 25, 15, 10, 10, 10, 8, 5, 5, 12]
    )[0]

    if category == "income":
        amount = round(random.uniform(3000, 7000), 2)
        merchant = "Employer Inc"
    else:
        amount = -round(random.uniform(5, 200), 2)
        merchant = random.choice(merchants.get(category, ["Unknown"]))

    data.append([date.date(), merchant, category, amount])

df = pd.DataFrame(data, columns=["date", "merchant", "category", "amount"])

df = df.sort_values("date")

output_path = BASE_DIR / "data" / "sample"
output_path.mkdir(parents=True, exist_ok=True)

file_path = output_path / "transactions.csv"

df.to_csv(file_path, index=False)

print("Generated 500 synthetic transactions 🚀")