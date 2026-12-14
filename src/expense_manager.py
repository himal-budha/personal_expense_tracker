
import pandas as pd

from src.data_manager import load_expenses, save_expenses


def add_expense(date, category, amount, description):
    """Add a new expense."""

    df = load_expenses()

    # Generate a unique ID
    new_id = (
        int(df["id"].max()) + 1
        if not df.empty
        else 1
    )

    new_expense = {
        "id": new_id,
        "date": str(date),
        "category": category,
        "amount": float(amount),
        "description": description
    }

    # Add new expense
    new_row = pd.DataFrame([new_expense])

    df = pd.concat(
        [df, new_row],
        ignore_index=True
    )

    save_expenses(df)

    return True


def delete_expense(expense_id):
    """Delete an expense using its ID."""

    df = load_expenses()

    df = df[df["id"] != expense_id]

    save_expenses(df)
