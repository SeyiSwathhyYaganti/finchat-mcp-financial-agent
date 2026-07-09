import json
import os
from datetime import datetime


GOAL_FILE = "data/financial_goals.json"


def set_financial_goal(
    goal_name: str,
    target_amount: float,
    target_date: str,
    current_saved: float = 0,
):
    """
    Save a financial goal.

    Parameters:
    - goal_name: Name of the goal (example: Emergency Fund, House, Savings)
    - target_amount: Total amount to save
    - target_date: Target completion date (YYYY-MM-DD)
    - current_saved: Amount already saved
    """

    # Create data directory if missing
    os.makedirs("data", exist_ok=True)

    goal = {
        "goal_name": goal_name,
        "target_amount": target_amount,
        "current_saved": current_saved,
        "remaining_amount": target_amount - current_saved,
        "target_date": target_date,
        "created_at": datetime.now().isoformat()
    }

    # Load existing goals
    goals = []

    if os.path.exists(GOAL_FILE):
        with open(GOAL_FILE, "r") as file:
            goals = json.load(file)

    goals.append(goal)

    # Save goal
    with open(GOAL_FILE, "w") as file:
        json.dump(goals, file, indent=4)

    return {
        "status": "success",
        "message": f"Goal '{goal_name}' created successfully",
        "goal": goal
    }