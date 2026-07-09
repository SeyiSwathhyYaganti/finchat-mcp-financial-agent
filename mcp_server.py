import sys
from typing import Any

from mcp.server.fastmcp import FastMCP

from tools.query_transactions import query_transactions as fetch_transactions
from tools.add_transactions import add_transactions as save_transactions
from tools.spending_summary import get_spending_summary as calculate_summary
from tools.financial_insights import (get_financial_insights as generate_insights)
from tools.set_financial_goal import (set_financial_goal as create_goal)
from tools.get_goal_progress import (get_goal_progress as calculate_goal_progress)
from tools.update_financial_goal import (update_financial_goal as modify_goal)


mcp = FastMCP("FinChat")

# Debug helper
def debug(msg):
    print(f"[DEBUG] {msg}", file=sys.stderr, flush=True)

debug("Initializing MCP server...")

@mcp.tool()
def ping():
    debug("ping tool called")
    return {"status": "ok"}

@mcp.tool()
def get_transactions(
    category: str | None = None,
    start_date: str | None = None,
    end_date: str | None = None,
    merchant: str | None = None
) -> dict:
    """Retrieve financial transactions based on filters.

    Use this tool when the user asks to view, search, or analyze past transactions.

    Filters:
    - category: income, groceries, rent, utilities, restaurants, shopping, transport, subscriptions, healthcare, entertainment
    - start_date: YYYY-MM-DD (inclusive)
    - end_date: YYYY-MM-DD (inclusive)
    - merchant: filter by store or payee name

    Returns:
    - list of matching transactions
    - summary metadata (if available)
    """

    debug(
        f"get_transactions called with "
        f"category={category}, start_date={start_date}, end_date={end_date}, merchant={merchant}"
    )

    try:
        result = fetch_transactions(category, start_date, end_date, merchant)
        return {
            "transactions": result,
            "count": len(result) if result else 0
        }
    except Exception as exc:
        debug(f"get_transactions error: {str(exc)}")
        return {
            "transactions": [],
            "count": 0,
            "error": str(exc)
        }
        
@mcp.tool()
def add_transactions(transactions: list[dict[str, Any]]) -> dict:
    """Add one or more financial transactions from chat.

    Each transaction must include:
    - date: YYYY-MM-DD
    - merchant: store or payee name
    - category: income, groceries, rent, utilities, restaurants, shopping,
      transport, subscriptions, healthcare, or entertainment
    - amount: positive for income, negative for expenses
    """
    debug(f"add_transactions called with {len(transactions)} transaction(s)")
    try:
        return save_transactions(transactions)
    except ValueError as exc:
        return {"added": 0, "error": str(exc)}

@mcp.tool()
def get_spending_summary(
    category: str | None = None,
    start_date: str | None = None,
    end_date: str | None = None,
    group_by: str | None = None,
) -> dict:
    """Analyze spending patterns.

    Use this tool for questions about:
    - total spending
    - average spending
    - category breakdowns
    - merchant spending
    - monthly spending trends

    Examples:
    - "How much did I spend in July?"
    - "Show my grocery spending."
    - "Break down my spending by category."
    - "Show my monthly expenses."
    """

    debug(
        f"get_spending_summary called: "
        f"category={category}, "
        f"start={start_date}, "
        f"end={end_date}, "
        f"group_by={group_by}"
    )

    try:
        return calculate_summary(
            category=category,
            start_date=start_date,
            end_date=end_date,
            group_by=group_by,
        )

    except Exception as exc:
        debug(f"Summary error: {exc}")
        return {
            "error": str(exc)
        }

@mcp.tool()
def get_financial_insights(
    start_date: str | None = None,
    end_date: str | None = None,
) -> dict:
    """Analyze financial behavior and generate insights.

    Use this tool when users ask:
    - Analyze my spending
    - How am I spending money?
    - What can I improve?
    - What are my biggest expenses?
    - Give me financial insights

    Returns:
    - spending patterns
    - highest spending categories
    - recommendations
    """

    debug(
        f"get_financial_insights called "
        f"start={start_date}, end={end_date}"
    )

    try:
        return generate_insights(
            start_date=start_date,
            end_date=end_date,
        )

    except Exception as exc:
        debug(f"Insight error: {exc}")

        return {
            "error": str(exc)
        }

@mcp.tool()
def set_financial_goal(
    goal_name: str,
    target_amount: float,
    target_date: str,
    current_saved: float = 0,
) -> dict:
    """Create a financial savings goal.

    Use this tool when a user wants to create or track
    a financial goal.

    Examples:
    - "I want to save $50,000 in 2 years"
    - "Create a vacation fund goal of $5000"
    - "Set an emergency fund goal"

    Parameters:
    - goal_name: Name of the goal
    - target_amount: Target savings amount
    - target_date: Goal deadline YYYY-MM-DD
    - current_saved: Amount already saved
    """

    debug(
        f"set_financial_goal called: "
        f"{goal_name}, {target_amount}, {target_date}"
    )

    try:
        return create_goal(
            goal_name=goal_name,
            target_amount=target_amount,
            target_date=target_date,
            current_saved=current_saved,
        )

    except Exception as exc:
        debug(f"Goal error: {exc}")
        return {
            "error": str(exc)
        }

@mcp.tool()
def get_goal_progress(
    goal_name: str
) -> dict:
    """Check progress toward a financial goal.

    Use this tool when users ask:
    - Am I on track to reach my goal?
    - How much more do I need to save?
    - How much should I save monthly?
    - Show my goal progress.

    Example:
    "Am I on track for my $50k savings goal?"
    """

    debug(
        f"get_goal_progress called: {goal_name}"
    )


    try:
        return calculate_goal_progress(
            goal_name
        )

    except Exception as exc:
        debug(
            f"Goal progress error: {exc}"
        )

        return {
            "error": str(exc)
        }

@mcp.tool()
def update_financial_goal(
    goal_name: str,
    current_saved: float | None = None,
    target_amount: float | None = None,
    target_date: str | None = None,
) -> dict:
    """Update an existing financial goal.

    Use this tool when users want to:
    - update saved amount
    - change goal amount
    - change goal deadline

    Examples:
    - "I saved another $5000 for my savings goal."
    - "Update my goal to $75,000."
    - "Change my deadline to 2029-01-01."
    """

    debug(
        f"update_financial_goal called: {goal_name}"
    )

    try:
        return modify_goal(
            goal_name=goal_name,
            current_saved=current_saved,
            target_amount=target_amount,
            target_date=target_date,
        )

    except Exception as exc:
        debug(
            f"Update goal error: {exc}"
        )

        return {
            "error": str(exc)
        }
        
debug("Registering tools completed")

if __name__ == "__main__":
    debug("Starting MCP server (stdio transport)...")
    mcp.run(transport="stdio")
    debug("MCP server stopped")  # will only show if it exits