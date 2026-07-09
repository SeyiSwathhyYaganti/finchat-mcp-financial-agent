import json
import os
from datetime import datetime


GOAL_FILE = "data/financial_goals.json"


def get_goal_progress(goal_name: str):
    """
    Calculate progress toward a financial goal.

    Returns:
    - target amount
    - current saved amount
    - remaining amount
    - completion percentage
    - required monthly savings
    """

    if not os.path.exists(GOAL_FILE):
        return {
            "error": "No financial goals found."
        }


    with open(GOAL_FILE, "r") as file:
        goals = json.load(file)


    # Find requested goal
    goal = next(
        (
            g for g in goals
            if g["goal_name"].lower() == goal_name.lower()
        ),
        None
    )


    if not goal:
        return {
            "error": f"Goal '{goal_name}' not found."
        }


    target_amount = goal["target_amount"]
    current_saved = goal["current_saved"]
    target_date = goal["target_date"]


    remaining = max(
        target_amount - current_saved,
        0
    )


    progress_percentage = round(
        (current_saved / target_amount) * 100,
        2
    )


    # Calculate months remaining
    target = datetime.strptime(
        target_date,
        "%Y-%m-%d"
    )

    today = datetime.today()


    months_remaining = (
        (target.year - today.year) * 12
        + target.month - today.month
    )


    required_monthly_saving = round(
        remaining / months_remaining,
        2
    ) if months_remaining > 0 else remaining


    return {
        "goal_name": goal_name,
        "target_amount": target_amount,
        "current_saved": current_saved,
        "remaining_amount": remaining,
        "progress_percentage": progress_percentage,
        "target_date": target_date,
        "months_remaining": months_remaining,
        "required_monthly_saving": required_monthly_saving
    }