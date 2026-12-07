"""Load the Fitbit CSV files and print a first inspection report for each."""

from pathlib import Path

import pandas as pd

DATA_FILES = [
    Path("data/raw/dailyActivity_merged.csv"),
    Path("data/raw/sleepDay_merged.csv"),
    Path("data/raw/weightLogInfo_merged.csv"),
]


def load_data(path: Path) -> pd.DataFrame:
    """Read a CSV file into a DataFrame (a table)."""
    if not path.exists():
        raise FileNotFoundError(f"Data file not found: {path}")
    return pd.read_csv(path)


def inspect_data(df: pd.DataFrame) -> None:
    """Print the basic facts about a DataFrame."""
    print("----- SHAPE (rows, columns) -----")
    print(df.shape)

    print("\n----- FIRST 5 ROWS -----")
    print(df.head().to_string())

    print("\n----- COLUMN TYPES -----")
    print(df.dtypes)

    print("\n----- MISSING VALUES PER COLUMN -----")
    print(df.isna().sum())

    print("\n----- DUPLICATE ROWS -----")
    print(df.duplicated().sum())

    print("\n----- NUMBER OF UNIQUE USERS -----")
    print(df["Id"].nunique())

    print("\n----- SUMMARY STATISTICS -----")
    print(df.describe().T.to_string())


def main() -> None:
    """Inspect every data file, one after another."""
    for path in DATA_FILES:
        print(f"\n{'=' * 60}")
        print(f"FILE: {path.name}")
        print("=" * 60)
        inspect_data(load_data(path))


if __name__ == "__main__":
    main()