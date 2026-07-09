from tools.spending_summary import get_spending_summary


def get_financial_insights(
    start_date=None,
    end_date=None,
):
    """
    Generate financial insights based on spending patterns.

    Provides:
    - highest spending categories
    - spending observations
    - saving opportunities
    """

    summary = get_spending_summary(
        start_date=start_date,
        end_date=end_date,
        group_by="category"
    )

    insights = []

    total_spent = summary.get("total_spent", 0)
    breakdown = summary.get("breakdown", {})

    if not breakdown:
        return {
            "insights": [
                "No transaction data available for this period."
            ]
        }


    # Find highest spending category
    highest_category = max(
        breakdown,
        key=breakdown.get
    )

    highest_amount = breakdown[highest_category]


    insights.append(
        f"Your highest spending category was "
        f"{highest_category} with ${highest_amount:.2f}."
    )


    # Restaurant spending check
    restaurant_spending = breakdown.get(
        "restaurants",
        0
    )

    if restaurant_spending > total_spent * 0.2:
        insights.append(
            "Restaurant spending makes up more than "
            "20% of your total expenses."
        )


    # Shopping spending check
    shopping_spending = breakdown.get(
        "shopping",
        0
    )

    if shopping_spending > 500:
        insights.append(
            "Shopping expenses are relatively high "
            "during this period."
        )


    insights.append(
        f"Total spending for this period was "
        f"${total_spent:.2f}."
    )


    return {
        "total_spent": total_spent,
        "top_category": highest_category,
        "insights": insights
    }