
import pandas as pd
import numpy as np
from pathlib import Path


# -----------------------------------------
# 1. PROJECT CONFIGURATION
# -----------------------------------------

BASE_DIR = Path(__file__).resolve().parent

INPUT_FILE = BASE_DIR / "transactions.csv"

REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(exist_ok=True)


# -----------------------------------------
# 2. LOAD FINANCIAL DATA
# -----------------------------------------

def load_transactions(file_path):

    try:

        df = pd.read_csv(file_path)

        print("\nFinancial dataset loaded successfully.")

        return df

    except FileNotFoundError:

        print("Error: CSV file not found.")

        return pd.DataFrame()

    except Exception as error:

        print("Error while loading data:", error)

        return pd.DataFrame()


# -----------------------------------------
# 3. CLEAN FINANCIAL DATA
# -----------------------------------------

def clean_transactions(df):

    required_columns = [
        "date",
        "asset",
        "symbol",
        "transaction_type",
        "quantity",
        "price"
    ]

    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:

        raise ValueError(
            f"Missing columns: {missing_columns}"
        )

    df = df.copy()

    df["date"] = pd.to_datetime(
        df["date"],
        errors="coerce"
    )

    df["quantity"] = pd.to_numeric(
        df["quantity"],
        errors="coerce"
    )

    df["price"] = pd.to_numeric(
        df["price"],
        errors="coerce"
    )

    df["asset"] = df["asset"].astype("string").str.strip()

    df["symbol"] = df["symbol"].astype("string").str.strip()

    df["transaction_type"] = (
        df["transaction_type"]
        .astype("string")
        .str.strip()
        .str.upper()
    )

    print("\nMissing values before cleaning:")

    print(df.isnull().sum())

    duplicate_count = df.duplicated().sum()

    print("\nDuplicate records:", duplicate_count)

    df = df.drop_duplicates()

    df = df.dropna(
        subset=required_columns
    )

    df = df[
        df["transaction_type"].isin(["BUY", "SELL"])
    ]

    df = df[
        (df["quantity"] > 0) &
        (df["price"] > 0)
    ]

    df = df[
        (df["asset"] != "") &
        (df["symbol"] != "")
    ]

    df = df.reset_index(drop=True)

    return df


# -----------------------------------------
# 4. CALCULATE TRANSACTION VALUES
# -----------------------------------------

def calculate_transaction_values(df):

    df = df.copy()

    df["transaction_value"] = (
        df["quantity"] * df["price"]
    )

    return df


# -----------------------------------------
# 5. GENERATE ASSET SUMMARY
# -----------------------------------------

def generate_asset_summary(df):

    summary = (
        df.groupby("asset")
        .agg(
            transaction_count=("symbol", "count"),
            total_transaction_value=(
                "transaction_value",
                "sum"
            ),
            average_price=("price", "mean")
        )
        .reset_index()
    )

    return summary


# -----------------------------------------
# 6. GENERATE SYMBOL SUMMARY
# -----------------------------------------

def generate_symbol_summary(df):

    summary = (
        df.groupby("symbol")
        .agg(
            total_quantity=("quantity", "sum"),
            total_transaction_value=(
                "transaction_value",
                "sum"
            )
        )
        .reset_index()
    )

    return summary


# -----------------------------------------
# 7. GENERATE BUY/SELL SUMMARY
# -----------------------------------------

def generate_transaction_summary(df):

    summary = (
        df.groupby("transaction_type")
        ["transaction_value"]
        .sum()
        .reset_index()
    )

    return summary


# -----------------------------------------
# 8. GENERATE PRICE STATISTICS
# -----------------------------------------

def generate_price_statistics(df):

    prices = df["price"].to_numpy()

    statistics = {
        "average_price": float(np.mean(prices)),
        "minimum_price": float(np.min(prices)),
        "maximum_price": float(np.max(prices)),
        "price_std_deviation": float(np.std(prices))
    }

    return statistics


# -----------------------------------------
# 9. SAVE REPORTS
# -----------------------------------------

def save_reports(
    df,
    asset_summary,
    symbol_summary,
    transaction_summary
):

    df.to_csv(
        REPORT_DIR / "cleaned_transactions.csv",
        index=False
    )

    asset_summary.to_csv(
        REPORT_DIR / "asset_summary.csv",
        index=False
    )

    symbol_summary.to_csv(
        REPORT_DIR / "symbol_summary.csv",
        index=False
    )

    transaction_summary.to_csv(
        REPORT_DIR / "transaction_summary.csv",
        index=False
    )

    print("\nReports saved successfully.")


# -----------------------------------------
# 10. MAIN EXECUTION
# -----------------------------------------

def main():

    print("=" * 50)

    print("FINANCIAL DATA ANALYSIS SYSTEM")

    print("=" * 50)

    # Load dataset
    df = load_transactions(INPUT_FILE)

    if df.empty:

        print("No financial records available.")

        return

    # Clean dataset
    df = clean_transactions(df)

    if df.empty:

        print("No valid transactions after cleaning.")

        return

    # Calculate transaction values
    df = calculate_transaction_values(df)

    # Generate summaries
    asset_summary = generate_asset_summary(df)

    symbol_summary = generate_symbol_summary(df)

    transaction_summary = generate_transaction_summary(df)

    # Generate price statistics
    statistics = generate_price_statistics(df)

    # Display results
    print("\nCLEANED TRANSACTIONS")

    print(df.to_string(index=False))

    print("\nASSET SUMMARY")

    print(asset_summary.to_string(index=False))

    print("\nSYMBOL SUMMARY")

    print(symbol_summary.to_string(index=False))

    print("\nBUY/SELL SUMMARY")

    print(transaction_summary.to_string(index=False))

    print("\nPRICE STATISTICS")

    for key, value in statistics.items():

        print(f"{key}: {value:.2f}")

    # Save reports
    save_reports(
        df,
        asset_summary,
        symbol_summary,
        transaction_summary
    )

    print("\nFinancial analysis completed.")


if __name__ == "__main__":

    main()
