"""Load the Fitbit daily activity CSV and print a first inspection report."""

from pathlib import Path

import pandas as pd

DATA_PATH = Path("data/raw/dailyActivity_merged.csv")


def load_data(path: Path = DATA_PATH) -> pd.DataFrame:
    """Read the CSV file into a DataFrame (a table)."""
    if not path.exists():
        raise FileNotFoundError(f"Data file not found: {path}")
    return pd.read_csv(path)


def inspect_data(df: pd.DataFrame) -> None:
    """Print the basic facts about a DataFrame."""
    print("----- SHAPE (rows, columns) -----")
    print(df.shape)

    print("\n----- FIRST 5 ROWS -----")
    print(df.head())

    print("\n----- COLUMN TYPES -----")
    print(df.dtypes)

    print("\n----- MISSING VALUES PER COLUMN -----")
    print(df.isna().sum())

    print("\n----- DUPLICATE ROWS -----")
    print(df.duplicated().sum())

    print("\n----- NUMBER OF UNIQUE USERS -----")
    print(df["Id"].nunique())

    print("\n----- SUMMARY STATISTICS -----")
    print(df.describe())

    print("\n----- DAYS WITH ZERO STEPS -----")
    print((df["TotalSteps"]==0).sum())


def main() -> None:
    """Load the data and print the inspection report."""
    df = load_data()
    inspect_data(df)


if __name__ == "__main__":
    main()