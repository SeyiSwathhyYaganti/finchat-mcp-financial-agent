from collections import defaultdict

from tools.query_transactions import query_transactions


def get_spending_summary(
    category=None,
    start_date=None,
    end_date=None,
    group_by=None,
):
    """
    Generate spending summaries from transaction data.

    Supports:
    - Total spending
    - Transaction count
    - Average transaction amount
    - Category breakdown
    - Merchant breakdown
    - Monthly breakdown

    Parameters:
    - category: Filter by category
    - start_date: Start date (YYYY-MM-DD)
    - end_date: End date (YYYY-MM-DD)
    - group_by: category, merchant, or month
    """

    transactions = query_transactions(
        category=category,
        start_date=start_date,
        end_date=end_date,
    )

    if not transactions:
        return {
            "total_spent": 0,
            "transaction_count": 0,
            "average_transaction": 0,
            "breakdown": {}
        }

    # Only expenses
    expenses = [
        t for t in transactions
        if t["amount"] < 0
    ]

    total_spent = round(
        sum(abs(t["amount"]) for t in expenses),
        2
    )

    transaction_count = len(expenses)

    average_transaction = round(
        total_spent / transaction_count,
        2
    ) if transaction_count else 0


    result = {
        "total_spent": total_spent,
        "transaction_count": transaction_count,
        "average_transaction": average_transaction,
        "breakdown": {}
    }


    # Category / Merchant / Month breakdown
    if group_by:

        breakdown = defaultdict(float)

        for transaction in expenses:

            amount = abs(transaction["amount"])

            if group_by == "category":
                key = transaction["category"]

            elif group_by == "merchant":
                key = transaction["merchant"]

            elif group_by == "month":
                key = transaction["date"][:7]   # YYYY-MM

            else:
                raise ValueError(
                    "group_by must be category, merchant, or month"
                )

            breakdown[key] += amount


        result["breakdown"] = {
            key: round(value, 2)
            for key, value in breakdown.items()
        }


    return result