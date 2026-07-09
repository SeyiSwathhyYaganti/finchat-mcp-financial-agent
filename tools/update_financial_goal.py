import json
import os


GOAL_FILE = "data/financial_goals.json"


def update_financial_goal(
    goal_name: str,
    current_saved: float | None = None,
    target_amount: float | None = None,
    target_date: str | None = None,
):
    """
    Update an existing financial goal.

    Parameters:
    - goal_name: Name of the goal to update
    - current_saved: Update saved amount
    - target_amount: Update target amount
    - target_date: Update target deadline
    """

    if not os.path.exists(GOAL_FILE):
        return {
            "error": "No financial goals found."
        }


    # Read existing goals
    with open(GOAL_FILE, "r") as file:
        goals = json.load(file)


    goal_found = False


    for goal in goals:

        if goal["goal_name"].lower() == goal_name.lower():

            goal_found = True

            # Update only provided fields
            if current_saved is not None:
                goal["current_saved"] = current_saved

            if target_amount is not None:
                goal["target_amount"] = target_amount

            if target_date is not None:
                goal["target_date"] = target_date


            # Recalculate remaining amount
            goal["remaining_amount"] = (
                goal["target_amount"]
                - goal["current_saved"]
            )


            break


    if not goal_found:
        return {
            "error": f"Goal '{goal_name}' not found."
        }


    # Save updated goals
    with open(GOAL_FILE, "w") as file:
        json.dump(
            goals,
            file,
            indent=4
        )


    return {
        "status": "success",
        "message": f"Goal '{goal_name}' updated.",
        "goal": goal
    }