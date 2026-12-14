
import pandas as pd
from pathlib import Path

# Define data directory
DATA_DIR = Path(__file__).resolve().parent.parent / "data"
DATA_FILE = DATA_DIR / "expenses.csv"

# Define columns
COLUMNS = [
    "id",
    "date",
    "category",
    "amount",
    "description"
]


def load_expenses():
    """Load expenses from CSV."""

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    # Create CSV with headers if it doesn't exist
    if not DATA_FILE.exists() or DATA_FILE.stat().st_size == 0:
        df = pd.DataFrame(columns=COLUMNS)
        save_expenses(df)
        return df

    try:
        df = pd.read_csv(DATA_FILE)

        # Ensure required columns exist
        if not all(col in df.columns for col in COLUMNS):
            raise ValueError("Invalid expense CSV structure.")

        return df

    except pd.errors.EmptyDataError:
        df = pd.DataFrame(columns=COLUMNS)
        save_expenses(df)
        return df


def save_expenses(df):
    """Save expenses to CSV."""

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    df.to_csv(DATA_FILE, index=False)
