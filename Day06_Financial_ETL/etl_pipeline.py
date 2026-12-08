import json
from datetime import datetime, timezone

import pandas as pd
import requests


# --------------------------------------------------
# 1. EXTRACT
# --------------------------------------------------

def get_mock_api_response():
    """
    Mock API response for learning.
    In a real application, this data would come from
    an HTTP request to a financial-data provider.
    """
    return {
        "data": [
            {
                "symbol": "ABC",
                "date": "2026-12-07",
                "price": "150.25",
                "currency": "INR"
            },
            {
                "symbol": "XYZ",
                "date": "2026-12-07",
                "price": "190.50",
                "currency": "INR"
            },
            {
                "symbol": "FUND1",
                "date": "2026-12-07",
                "price": "125.00",
                "currency": "INR"
            },
            {
                "symbol": "BAD1",
                "date": "2026-12-07",
                "price": "not-a-price",
                "currency": "INR"
            }
        ]
    }


def extract_data():
    response_data = get_mock_api_response()

    # Convert the JSON-like structure into a DataFrame
    return pd.DataFrame(response_data["data"])


# --------------------------------------------------
# 2. TRANSFORM
# --------------------------------------------------

def transform_data(df):
    df = df.copy()

    # Standardize column names
    df.columns = [column.strip().lower() for column in df.columns]

    # Remove surrounding whitespace from text fields
    df["symbol"] = df["symbol"].astype(str).str.strip().str.upper()
    df["currency"] = df["currency"].astype(str).str.strip().str.upper()

    # Convert values to appropriate types
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["price"] = pd.to_numeric(df["price"], errors="coerce")

    # Remove rows with missing or invalid required values
    df = df.dropna(subset=["symbol", "date", "price"])

    # Remove rows with non-positive prices
    df = df[df["price"] > 0]

    # Keep only expected currencies for this exercise
    df = df[df["currency"] == "INR"]

    # Remove duplicate symbol/date records
    df = df.drop_duplicates(subset=["symbol", "date"], keep="last")

    return df


# --------------------------------------------------
# 3. LOAD
# --------------------------------------------------

def load_data(df, output_file="clean_market_data.csv"):
    df.to_csv(output_file, index=False)
    print(f"Saved {len(df)} cleaned rows to {output_file}")


# --------------------------------------------------
# 4. RUN PIPELINE
# --------------------------------------------------

def run_pipeline():
    print("Starting financial ETL pipeline...")

    raw_df = extract_data()

    print("\nExtracted data:")
    print(raw_df)

    cleaned_df = transform_data(raw_df)

    print("\nTransformed data:")
    print(cleaned_df)

    load_data(cleaned_df)

    print("\nETL pipeline completed.")


if __name__ == "__main__":
    run_pipeline()