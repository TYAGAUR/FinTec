# Day 6: Financial APIs and ETL

## What you will learn

This lesson shows how an application can collect financial information, clean it, and save it in a form that a dashboard can use. The process is called **ETL**: Extract, Transform, Load.

Think of ETL like preparing ingredients for a recipe:

1. **Extract** the raw data from a source.
2. **Transform** it by fixing formats and rejecting invalid entries.
3. **Load** the cleaned data into a file or database.

The lesson starts with a mock API response, so you can learn without an API account or live market data. One sample row has an invalid price; the cleaning step should remove it. The example is fictional and is not investment advice.

## Important terms in simple language

| Term | Simple explanation |
|---|---|
| API | A way for one program to request information from another program |
| JSON | A common text format for organizing data as names and values |
| DataFrame | A table of rows and columns in Pandas |
| Validation | Checking that data follows rules before using it |
| Duplicate | The same record appearing more than once |
| Rate limit | A limit on how many requests an API allows in a period |
| Timeout | A request took too long and was stopped |

## Today's plan

| Time | Activity |
|---:|---|
| 30 minutes | Learn APIs, JSON and ETL |
| 30 minutes | Inspect and clean sample data |
| 60 minutes | Build the Python ETL script |
| 30 minutes | Add validation and error handling |
| 30 minutes | Practise interview questions and assignment |

## Create and run the project

Create a folder named `Day06_Financial_ETL` with `etl_pipeline.py` and `requirements.txt`. Put these package names in `requirements.txt`:

```text
pandas
requests
```

In the VS Code terminal, run:

```powershell
python -m pip install -r requirements.txt
python .\etl_pipeline.py
```

The script should print the data it extracted and cleaned, then save `clean_market_data.csv`. The row with `not-a-price` should not appear in the cleaned output because it cannot be converted into a valid number.

## Why the checks matter

A computer cannot safely calculate with a price such as `not-a-price`. It also needs dates in a consistent format and symbols without accidental spaces. The pipeline cleans those fields, keeps only positive INR prices, and removes duplicate symbol-and-date entries.

When you later use a real provider, use its documented URL and rules. Protect API keys, check request failures and rate limits, and confirm what currency and timing its prices use. Do not guess API endpoints.

## How to study

1. Read the mock response and identify which record is invalid.
2. Follow the data through Extract, Transform and Load.
3. Run the script and open the generated CSV file.
4. Try the assignment, especially saving rejected rows so they can be reviewed.
5. Explain why real financial data should be checked before calculations use it.

The original lesson and its code examples are preserved below unchanged.

Day 6 — Financial APIs and ETL
Goal: Learn how to retrieve financial data from an API, transform it into a clean format, and load it into a dataset your dashboard can use.
Study time: 3 hours
Tools: Python, requests, Pandas
Today’s workflow: API → Extract → Transform → Load (ETL)
We’ll use a mock API response first so you can practice without an API key, subscription, or live-market-data dependency.
1. Three-hour schedule
Time	Activity
0:00–0:30	Understand APIs, JSON, and ETL
0:30–1:00	Inspect and normalize sample API data
1:00–2:00	Build a reusable Python ETL script
2:00–2:30	Add validation and error handling
2:30–3:00	Interview questions and assignment
2. Key concepts
What is an API?
An API lets one application request data or services from another application.
A financial-data API might provide:
•	Current or historical prices
•	Exchange rates
•	Company information
•	Fund or instrument details
A typical request returns JSON, which Python can convert into dictionaries and lists.
What is ETL?
•	Extract: Retrieve data from a source, such as an API or CSV file.
•	Transform: Clean, validate, and reshape the data.
•	Load: Save it to a destination, such as a CSV file or database.
For a financial analytics application, ETL helps ensure that data is consistent before calculations and charts use it.
3. Create the project
Create this structure in VS Code:
Day06_Financial_ETL/
│
├── etl_pipeline.py
└── requirements.txt
In requirements.txt:
pandas
requests
Install the packages:
python -m pip install -r requirements.txt
4. Build the ETL pipeline
Create etl_pipeline.py and paste the following code.
</>Python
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


Run it:
python etl_pipeline.py

The script should save clean_market_data.csv. The invalid price row should be removed during transformation.
5. Understand the result
The pipeline performs these operations:
Stage	What it does
Extract	Reads the mock API’s data structure
Transform	Standardizes text, parses dates, converts prices, removes invalid rows and duplicates
Load	Writes cleaned data to a CSV file
Why validation matters: If a price is stored as text, or a date cannot be parsed, downstream calculations may fail or produce misleading results. The pipeline removes those rows rather than treating them as valid financial data.
6. Optional: Make a real HTTP request
The mock response lets you complete the exercise reliably. A real API call usually follows this pattern:
</>Python
def extract_from_api(url, params=None):
    response = requests.get(
        url,
        params=params,
        timeout=20
    )

    response.raise_for_status()

    return response.json()

Important points:
•	Use the API provider’s documented URL and parameters.
•	Check its authentication and rate-limit requirements.
•	Handle request failures and missing fields.
•	Keep API keys out of source code and GitHub.
•	Verify whether prices are delayed, adjusted, or denominated in a particular currency.
Do not replace the mock URL with a guessed endpoint. Use a provider’s current documentation when you choose one.
7. Assignment
Extend your pipeline:
1.	Add a source column to the cleaned output.
2.	Add a validation rule that rejects blank symbols.
3.	Print how many rows were extracted, rejected, and loaded.
4.	Save rejected rows to rejected_market_data.csv instead of simply dropping them.
5.	Explain why duplicate records for the same symbol and date may need a defined rule.
Stretch task: Load the cleaned records into the SQLite database you created on Day 2.
8. Interview practice
Try answering aloud:
1.	What is an API?
2.	What is JSON, and how can Python process it?
3.	Explain the Extract, Transform, and Load stages.
4.	Why should an ETL pipeline validate financial data?
5.	How would you handle an API timeout or rate limit?
6.	Why should API keys not be committed to GitHub?
7.	What would you do if an API returned duplicate prices for the same date?
8.	Why should a financial-data pipeline preserve rejected records for review?
9. Completion checklist
•	The mock ETL script runs successfully.
•	Invalid price data is removed.
•	Clean data is saved to CSV.
•	I understand each ETL stage.
•	I added rejected-row reporting.
•	I can explain API errors, validation, and duplicate handling.
When you finish, send “Day 6 completed” or paste any error. Next is Day 7 — Financial PDF and Excel Extraction.
