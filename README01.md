# Day 1: Python for Financial Data Analysis - Beginner's Guide

## What you will learn

This lesson teaches you how to turn raw financial transactions into a clean, checked report.

Imagine your bank statements, investment purchases and sales are pages of a messy notebook. The final project in this guide reads the notebook, checks it, removes broken records, calculates values, adds totals and saves reports.

## 15-year-old-friendly mental model

| Python term | Picture it like |
|---|---|
| Variable | A labelled box that stores one value |
| List | A numbered row of boxes |
| Dictionary | A name tag connected to a value |
| Loop | Repeat one instruction for several items |
| Function | A reusable recipe |
| Exception | A problem caught instead of crashing the program |
| Pandas DataFrame | A spreadsheet inside Python |
| NumPy array | A number-only list for fast math |
| CSV | A spreadsheet saved as plain text |
| Transaction value | Quantity multiplied by price |

## 3-hour study plan

| Time | What to do |
|---:|---|
| 45 minutes | Try Python variables, lists, dictionaries, loops and exceptions |
| 45 minutes | Load and clean CSV data with Pandas |
| 45 minutes | Calculate statistics and returns with NumPy |
| 45 minutes | Run the complete project and prepare interview answers |

## Project folder

```text
Day01_Financial_Data_Analysis/
|-- transactions.csv
|-- financial_analysis.py
|-- requirements.txt
`-- reports/
```

## Install and run

```powershell
python -m pip install pandas numpy openpyxl
python financial_analysis.py
```

Put this in `requirements.txt`:

```text
pandas
numpy
openpyxl
```

## Key rules

- Check missing values before trusting calculations.
- Remove exact duplicate transactions.
- Convert dates and numbers before doing math.
- Allow only `BUY` and `SELL` transaction types.
- Reject zero or negative quantities and prices.
- Use the gross transaction totals for the summaries requested.
- For real money, prefer `Decimal` or fixed-precision database values.
- Never use sample prices as live market prices or investment advice.

## Output

The project should create:

```text
reports/
|-- cleaned_transactions.csv
|-- asset_summary.csv
|-- symbol_summary.csv
`-- transaction_summary.csv
```

For the supplied sample data:

| Metric | Result |
|---|---:|
| Total valid transactions | 10 |
| BUY transactions | 8 |
| SELL transactions | 2 |
| Gross BUY value | Rs 60,350 |
| Gross SELL value | Rs 11,100 |
| Total gross transaction value | Rs 71,450 |

These numbers describe transaction volume, not profit or current portfolio value.

## How to use this lesson

1. Read each explanation.
2. Copy each code example exactly.
3. Run it and predict the output before reading it.
4. Change one small value and rerun it.
5. Complete the coding assignment and knowledge test.

The original lesson and all of its code examples are preserved below unchanged.

Day 1 — Python for Financial Data Analysis
Beginner to practical
Today's objective: Learn how to use Python, Pandas and NumPy to process financial transactions, clean datasets, calculate investment values and generate analytical reports.
This is directly relevant to the job description, which requires Python-based financial applications, data cleaning, validation, analysis and integration of information from CSV, Excel and databases. 
FinTec.docx
You already have Pandas and NumPy in your resume, along with ETL and business analytics experience. Today we'll extend that foundation into financial-data processing. 
Gaurav_Tyagi_AI_Engineer_Resume6.docx
1. Today's learning roadmap
3-hour study schedule
1.	First 45 minutes — Python fundamentals
Variables, data types, lists, dictionaries, loops, functions and exception handling.
2.	Next 45 minutes — Pandas
DataFrames, CSV loading, filtering, grouping, sorting, missing values and duplicates.
3.	Next 45 minutes — NumPy and financial calculations
Arrays, numerical operations, investment value and returns.
4.	Last 45 minutes — Practical project and interview preparation
Build a financial transaction analysis program and test it.
2. Python fundamentals for financial applications
Before processing financial information, understand how Python represents data.
A. Variables and data types
A financial application commonly handles these data types:
Python type	Financial example
int	Number of shares
float	Share price
str	Asset name or symbol
bool	Transaction validation status
list	Multiple transactions
dict	One transaction's details
Example:
</>Python
investor_name = "Rahul"

quantity = 10
purchase_price = 1250.50

asset_type = "Equity"
is_valid = True

investment = quantity * purchase_price

print("Investor:", investor_name)
print("Investment:", investment)


Expected output:
Investor: Rahul
Investment: 12505.0
Important: Financial systems should generally use decimal-safe arithmetic, such as Python's Decimal, for precise monetary calculations. We will introduce this when we build transaction-level financial calculations. Pandas and NumPy are useful for analytics, but floating-point calculations can introduce small precision differences.
B. Lists
A list stores multiple values.
</>Python
stock_prices = [1250, 1280, 1300, 1275, 1320]

print(stock_prices)

print("First price:", stock_prices[0])

print("Latest price:", stock_prices[-1])

print("Number of prices:", len(stock_prices))


Expected output:
[1250, 1280, 1300, 1275, 1320]
First price: 1250
Latest price: 1320
Number of prices: 5
C. Dictionaries
A dictionary stores information using key-value pairs.
</>Python
transaction = {
    "symbol": "RELIANCE",
    "asset": "Equity",
    "quantity": 10,
    "price": 1250
}

print(transaction["symbol"])
print(transaction["quantity"])
print(transaction["price"])


Expected output:
RELIANCE
10
1250
This is useful when working with API responses containing financial data in JSON format.
D. Loops and conditions
Suppose you want to identify stocks whose price is greater than ₹1,300.
</>Python
stock_prices = [1250, 1280, 1350, 1400, 1200]

for price in stock_prices:

    if price > 1300:
        print("High price:", price)
    else:
        print("Normal price:", price)


Expected output:
Investment: 12500
F. Exception handling
Financial applications should not crash because a user enters invalid data.
</>Python
try:

    quantity = int(input("Enter quantity: "))
    price = float(input("Enter price: "))

    if quantity <= 0 or price <= 0:
        raise ValueError("Quantity and price must be positive")

    investment = quantity * price

    print("Investment:", investment)

except ValueError as error:

    print("Invalid input:", error)


Interview concept: Exception handling allows an application to handle unexpected input and failures gracefully.
3. Pandas — processing financial datasets
Pandas is one of the most important Python libraries for this role.
It helps us:
•	Read CSV and Excel files.
•	Clean financial data.
•	Filter transactions.
•	Calculate totals and averages.
•	Group transactions by asset.
•	Generate reports.
•	Prepare data for dashboards.
A. Install the required libraries
Open VS Code.
Create a project folder manually:
Project folder structure
Day01_Financial_Data_Analysis
transactions.csv
financial_analysis.py
requirements.txt
reports
Open the VS Code terminal and execute:
python -m pip install pandas numpy openpyxl
Put the following in requirements.txt:
pandas
numpy
openpyxl
B. Create your financial transaction dataset
Open transactions.csv and paste the following:
</>CSV
date,asset,symbol,transaction_type,quantity,price
2026-01-05,Equity,RELIANCE,BUY,10,1250
2026-01-10,Equity,TCS,BUY,5,3200
2026-01-15,Equity,RELIANCE,BUY,5,1280
2026-01-20,Equity,TCS,SELL,2,3300
2026-01-25,Mutual Fund,PARAG_PARIKH,BUY,20,150
2026-02-02,Mutual Fund,PARAG_PARIKH,BUY,10,155
2026-02-05,Equity,INFY,BUY,8,1450
2026-02-10,Equity,INFY,SELL,3,1500
2026-02-15,Fixed Income,GOVT_BOND,BUY,10,1000
2026-02-20,Equity,RELIANCE,BUY,2,1300


This is synthetic practice data. The prices are examples, not live market prices.
C. Load the CSV using Pandas
Create financial_analysis.py.
</>Python
import pandas as pd

# Load CSV file
df = pd.read_csv("transactions.csv")

# Display all records
print(df)

# Display first five records
print("\nFirst five records:")
print(df.head())

# Display dataset information
print("\nDataset information:")
print(df.info())

# Display statistical summary
print("\nStatistical summary:")
print(df.describe())


Run:
python financial_analysis.py
Understand these methods:
Method	Purpose
read_csv()	Reads CSV file
head()	Displays first five rows
tail()	Displays last five rows
info()	Displays column and data-type information
describe()	Generates statistical summary
shape	Returns number of rows and columns
columns	Returns column names
D. Data cleaning
Financial data often contains missing values, duplicate records and invalid entries.
Add this code after loading the dataset:
</>Python
# Convert date into datetime format
df["date"] = pd.to_datetime(
    df["date"],
    errors="coerce"
)

# Convert quantity and price into numeric values
df["quantity"] = pd.to_numeric(
    df["quantity"],
    errors="coerce"
)

df["price"] = pd.to_numeric(
    df["price"],
    errors="coerce"
)

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate records:")
print(df.duplicated().sum())

# Remove duplicate records
df = df.drop_duplicates()

# Remove rows with missing essential information
df = df.dropna(
    subset=[
        "date",
        "asset",
        "symbol",
        "transaction_type",
        "quantity",
        "price"
    ]
)

# Standardize transaction types
df["transaction_type"] = (
    df["transaction_type"]
    .str.upper()
    .str.strip()
)

# Remove invalid transaction types
df = df[
    df["transaction_type"].isin(["BUY", "SELL"])
]

# Remove invalid quantities and prices
df = df[
    (df["quantity"] > 0) &
    (df["price"] > 0)
]

print("\nCleaned dataset:")
print(df)


Why this matters: An inaccurate financial dataset can produce incorrect portfolio reports. Cleaning and validation should happen before calculations.
E. Calculate transaction value
Add:
</>Python
df["transaction_value"] = (
    df["quantity"] * df["price"]
)

print(
    df[
        [
            "symbol",
            "transaction_type",
            "quantity",
            "price",
            "transaction_value"
        ]
    ]
)

Example:
Symbol	Type	Quantity	Price	Transaction value
RELIANCE	BUY	10	1,250	₹12,500
TCS	BUY	5	3,200	₹16,000
RELIANCE	BUY	5	1,280	₹6,400
TCS	SELL	2	3,300	₹6,600
F. Grouping and aggregation
Now calculate total transaction value by asset.
</>Python
asset_summary = (
    df.groupby("asset")["transaction_value"]
    .sum()
)

print("\nAsset-wise transaction value:")
print(asset_summary)

Calculate transaction totals by symbol:
</>Python
symbol_summary = (
    df.groupby("symbol")["transaction_value"]
    .sum()
)

print("\nSymbol-wise transaction value:")
print(symbol_summary)

Calculate BUY and SELL totals:
</>Python
transaction_summary = (
    df.groupby("transaction_type")["transaction_value"]
    .sum()
)

print("\nTransaction summary:")
print(transaction_summary)


Important distinction: These are gross transaction values. A BUY and SELL are both included as positive transaction values in these summaries. They are not the same as net cash flow, current holdings or portfolio profit.
G. Filtering and sorting
Find all BUY transactions:
</>Python
buy_transactions = df[
    df["transaction_type"] == "BUY"
]

print(buy_transactions)

Find all RELIANCE transactions:
</>Python
reliance_transactions = df[
    df["symbol"] == "RELIANCE"
]

print(reliance_transactions)

Find transactions worth more than ₹10,000:
</>Python
high_value_transactions = df[
    df["transaction_value"] > 10000
]

print(high_value_transactions)

Sort transactions by value:
</>Python
sorted_df = df.sort_values(
    by="transaction_value",
    ascending=False
)

print(sorted_df)


4. NumPy — numerical and investment calculations
NumPy helps with efficient numerical calculations, arrays and statistical analysis.
A. Create an array
</>Python
import numpy as np

stock_prices = np.array([
    1250,
    1280,
    1300,
    1275,
    1320
])

print(stock_prices)


B. Calculate average, minimum and maximum
</>Python
print("Average:", np.mean(stock_prices))

print("Minimum:", np.min(stock_prices))

print("Maximum:", np.max(stock_prices))

print("Standard deviation:", np.std(stock_prices))


C. Calculate investment return
Suppose:
•	Initial investment = ₹10,000
•	Current value = ₹12,000
Absolute return:
\[ \text{Return} = 12,000 - 10,000 = ₹2,000 \]
Percentage return:
\[ \text{Return \%} = \frac{12,000-10,000}{10,000}\times100 =20\% \]
 
Python implementation:
</>Python
investment = 10000
current_value = 12000

absolute_return = current_value - investment

percentage_return = (
    absolute_return / investment
) * 100

print("Absolute return:", absolute_return)

print("Percentage return:", percentage_return)


Expected output:
Absolute return: 2000
Percentage return: 20.0

D. Calculate daily returns
For historical prices:
</>Python
 prices = np.array([
    100,
    105,
    103,
    110,
    115
])

daily_returns = (
    prices[1:] / prices[:-1]
) - 1

print(daily_returns)

print("Average daily return:", np.mean(daily_returns))


This calculates the percentage change between consecutive prices as decimal returns.
E. Understand volatility
Volatility measures how much returns vary over time.
</>Python
volatility = np.std(daily_returns)
print("Daily volatility:", volatility)

A higher standard deviation indicates greater variation in the observed returns. It is not, by itself, a complete measure of investment risk.
5. Complete Day 1 practical project
Now combine the concepts into one working program.
Open financial_analysis.py, remove the earlier practice code and paste this complete version:
</>Python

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


Run your project
In the VS Code terminal:
python financial_analysis.py
Your project should generate:
Generated reports
reports/
cleaned_transactions.csv
asset_summary.csv
symbol_summary.csv
transaction_summary.csv
Expected validation results for the supplied dataset:
Metric	Expected result
Total valid transactions	10
BUY transactions	8
SELL transactions	2
Gross BUY value	₹60,350
Gross SELL value	₹11,100
Total gross transaction value	₹71,450
Remember: these figures are transaction totals, not portfolio valuation or investment profit.
6. Interview preparation — Day 1
1. What is Pandas, and why is it useful in financial applications?
Pandas is a Python library for structured data analysis. It provides DataFrames and Series for loading, cleaning, filtering, grouping and analysing financial datasets.
Hide answer
2. What is the difference between a Pandas Series and a DataFrame?
A Series is a one-dimensional labelled data structure. A DataFrame is a two-dimensional labelled structure consisting of rows and columns.
Hide answer
3. What is the difference between loc and iloc?
loc selects data using labels; iloc selects data using integer positions.
Hide answer
4. How do you handle missing values in financial datasets?
First identify missing values using isnull().sum(). Then decide whether to remove, replace or flag them based on the meaning of the field. Never blindly fill missing prices or financial figures.
Hide answer
5. What is the purpose of groupby()?
groupby() divides data into groups based on one or more columns so we can perform aggregations such as sum, count, mean and maximum.
Hide answer
6. What is NumPy used for?
NumPy provides efficient numerical arrays and mathematical operations, including statistical calculations such as mean, standard deviation, minimum and maximum.
Hide answer
7. What is ETL?
ETL means Extract, Transform and Load. It extracts data from sources, cleans and transforms it, then loads it into a destination such as a database or analytics system.
Hide answer
8. How would you validate financial transactions?
Validate required fields, date formats, positive quantities and prices, permitted transaction types, duplicate records, valid symbols and business rules before calculations.
Hide answer
9. Why should financial calculations be handled carefully in Python?
Floating-point arithmetic can introduce small precision errors. For exact monetary calculations, use Decimal or a suitable fixed-precision database representation and apply consistent rounding rules.
Hide answer
10. How would you process a CSV file containing one million financial records?
Use efficient Pandas operations, select only required columns, define data types, process in chunks when necessary, avoid unnecessary Python loops, and consider database or distributed processing if the workload grows.
Hide answer
7. Practical coding assignment
Complete these five tasks yourself without copying the complete project code.
1.	Add three new transactions to transactions.csv.
2.	Find the total BUY value for each symbol.
3.	Find the symbol with the highest gross transaction value.
4.	Calculate the average transaction price for each asset.
5.	Export all transactions from February 2026 into february_transactions.csv.
Bonus challenge: Add a function that calculates the net quantity held for each symbol by subtracting SELL quantities from BUY quantities. This will help prepare you for Day 4's portfolio analytics.
8. Day 1  knowledge test
1. Which Pandas method loads a CSV file?
pd.read_csv() loads CSV files.
2. Which method identifies duplicate rows?
duplicated() identifies duplicate rows; drop_duplicates() removes them.
3. Which function calculates the average in NumPy?
np.mean() calculates the arithmetic mean.
4. What does groupby() help you do?
groupby() groups records for calculations such as sum and mean.
5. A transaction has quantity 10 and price ₹500. What is its transaction value?
10 × ₹500 = ₹5,000.
9. Day 1 completion checklist
Created the Day01_Financial_Data_Analysis project in VS Code
Installed Pandas, NumPy and openpyxl
Created transactions.csv
Practised Python lists, dictionaries, functions and exception handling
Loaded and cleaned the financial dataset using Pandas
Performed grouping, filtering and aggregation
Calculated numerical statistics using NumPy
Executed the complete financial analysis project
Generated all four CSV reports
Completed the coding assignment and knowledge test
Your Day 1 target: By the end of today, you should be able to explain how you load, validate, clean, analyse and report financial transaction data using Python.
When you finish, reply "Day 1 completed" or share your code/error output. I'll review your work and then take you to Day 2 — SQL and Financial Database Design, building on today's project.
