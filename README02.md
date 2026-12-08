# Day 2: SQL and Financial Database Design

## What you will learn

Today you will build a small database for an investment portfolio. Think of a database as a set of organized digital tables, a bit like connected spreadsheets.

The database will remember:

- which portfolios exist;
- which assets belong to those portfolios;
- when assets were bought or sold;
- what prices were recorded for those assets.

You will use SQL to ask questions about the saved information, such as "How many shares do I hold?" Python's built-in `sqlite3` library lets you practise without installing a database server.

## Database ideas in plain language

| Term | Simple meaning |
|---|---|
| Table | A spreadsheet for one kind of information |
| Row / record | One item in a table |
| Column | One detail about each item |
| Primary key | A unique ID for a row |
| Foreign key | An ID that points to a related row in another table |
| Constraint | A rule that stops invalid information being saved |
| SQL | The language used to ask the database questions |
| JOIN | Connect matching rows from related tables |
| GROUP BY | Put rows into groups before calculating totals |

Imagine `transactions` as a list of purchases and sales. It stores an `asset_id`, not the whole asset description. The `assets` table stores the asset details. A JOIN connects them when you need both.

## Today's 3-hour plan

| Time | Activity |
|---:|---|
| 45 minutes | Learn SQL commands, filters, keys and totals |
| 45 minutes | Understand the four connected tables |
| 60 minutes | Create the database, add sample records and run queries |
| 30 minutes | Use Python and Pandas, then try the assignment |

## Create and run the project

Make a folder named `Day02_Financial_SQL` containing:

```text
Day02_Financial_SQL/
|-- create_database.py
|-- financial_queries.py
`-- requirements.txt
```

In the VS Code terminal, change to that folder and run:

```powershell
python .\create_database.py
python .\financial_queries.py
```

The first script creates `financial_portfolio.db` in the same folder as `create_database.py` and prints `Database and tables created successfully.` The second script adds sample information and runs queries.

SQLite comes with Python, so it does not need a separate package installation. The Pandas section later uses Pandas, which you can install with:

```powershell
python -m pip install pandas
```

## Understand the four tables

```text
portfolios  ->  transactions  ->  assets  ->  market_prices
```

- A portfolio can have many transactions.
- Each transaction points to one portfolio and one asset.
- Each asset can have many recorded prices, one per date.
- Rules prevent things like a negative quantity or a transaction type other than `BUY` or `SELL`.

## Important: gross value is not profit

For each transaction, `quantity * price` gives its transaction value. Gross transaction totals add BUYs and SELLs as positive amounts. They do **not** tell you your profit, the money still invested, or the portfolio's current value.

The sample market prices and dates are practice data, not live financial information. The later current-value queries use the holdings calculated from BUY and SELL records together with those sample prices.

## How to study

1. Follow the lesson from top to bottom.
2. Keep the code examples exactly as shown.
3. Run each script from the VS Code terminal.
4. Read the query and predict what it will return before running it.
5. Try the assignment without copying a finished answer.
6. Explain what each table and query does in your own words.

The original lesson, including all code examples, is preserved below unchanged.

Day 2 — SQL and Financial Database Design
Hands-on SQL
Today's objective: Design a small financial database, store portfolio transactions and market prices, and write SQL queries to analyse holdings and transaction activity.
We'll use SQLite so you can practise locally without setting up a database server. The concepts transfer to PostgreSQL, which is also relevant to your resume and target role.
1. Today's roadmap
Time	Topic
45 min	SQL fundamentals: tables, keys, filtering and aggregation
45 min	Financial database design and relationships
60 min	Create tables and run financial queries
30 min	Connect Python to SQLite and complete the assignment
2. SQL fundamentals
SQL is used to store, retrieve and analyse structured data.
Core commands
Command	Purpose
SELECT	Retrieve data
WHERE	Filter records
ORDER BY	Sort results
GROUP BY	Aggregate records by category
JOIN	Combine related tables
INSERT	Add records
UPDATE	Modify records
DELETE	Remove records
Example:
</>SQL
SELECT symbol, quantity, price
FROM transactions
WHERE transaction_type = 'BUY'
ORDER BY date;

This retrieves BUY transactions and sorts them by date.
3. Design the financial database
For today's exercise, create four tables:
•	portfolios — portfolio details
•	assets — equity, mutual fund and fixed-income instruments
•	transactions — purchases and sales
•	market_prices — prices recorded for each asset on a date
Relationship overview
portfolios
    |
    | one portfolio has many transactions
    v
transactions
    |
    | each transaction refers to one asset
    v
assets
    |
    | each asset can have many prices
    v
market_prices
Important database concepts
•	Primary key: Uniquely identifies a record.
•	Foreign key: Connects a record to another table.
•	Normalization: Separates related information into tables to reduce duplication.
•	Constraint: Prevents invalid data, such as a negative quantity.
4. Create your project
Create this folder structure manually in VS Code:
Day02_Financial_SQL/
│
├── create_database.py
├── financial_queries.py
└── requirements.txt
No extra package is required for SQLite because Python includes the sqlite3 module.
5. Create the database and tables
In create_database.py, paste:
</>Python
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATABASE_FILE = BASE_DIR / "financial_portfolio.db"

connection = sqlite3.connect(DATABASE_FILE)

cursor = connection.cursor()

cursor.execute("PRAGMA foreign_keys = ON")


# -----------------------------------
# 1. PORTFOLIOS
# -----------------------------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS portfolios (
    portfolio_id INTEGER PRIMARY KEY,
    portfolio_name TEXT NOT NULL,
    owner_name TEXT NOT NULL
)
""")


# -----------------------------------
# 2. ASSETS
# -----------------------------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS assets (
    asset_id INTEGER PRIMARY KEY,
    symbol TEXT NOT NULL UNIQUE,
    asset_name TEXT NOT NULL,
    asset_type TEXT NOT NULL
)
""")


# -----------------------------------
# 3. TRANSACTIONS
# -----------------------------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS transactions (
    transaction_id INTEGER PRIMARY KEY,
    portfolio_id INTEGER NOT NULL,
    asset_id INTEGER NOT NULL,
    date TEXT NOT NULL,
    transaction_type TEXT NOT NULL,
    quantity REAL NOT NULL CHECK (quantity > 0),
    price REAL NOT NULL CHECK (price > 0),

    FOREIGN KEY (portfolio_id)
        REFERENCES portfolios(portfolio_id),

    FOREIGN KEY (asset_id)
        REFERENCES assets(asset_id),

    CHECK (transaction_type IN ('BUY', 'SELL'))
)
""")


# -----------------------------------
# 4. MARKET PRICES
# -----------------------------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS market_prices (
    price_id INTEGER PRIMARY KEY,
    asset_id INTEGER NOT NULL,
    price_date TEXT NOT NULL,
    closing_price REAL NOT NULL CHECK (closing_price > 0),

    FOREIGN KEY (asset_id)
        REFERENCES assets(asset_id),

    UNIQUE (asset_id, price_date)
)
""")


connection.commit()

connection.close()

print("Database and tables created successfully.")


Run it in the VS Code terminal:
python create_database.py
You should see:
Database and tables created successfully.
A file named financial_portfolio.db will appear in your project folder.
6. Insert sample financial data
Create financial_queries.py and paste this setup code first:
</>Python
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATABASE_FILE = BASE_DIR / "financial_portfolio.db"

connection = sqlite3.connect(DATABASE_FILE)
connection.execute("PRAGMA foreign_keys = ON")

cursor = connection.cursor()


# Add portfolio
cursor.execute("""
INSERT OR IGNORE INTO portfolios
(portfolio_id, portfolio_name, owner_name)
VALUES (1, 'Main Portfolio', 'Rahul')
""")


# Add assets
assets = [
    (1, "RELIANCE", "Reliance Industries", "Equity"),
    (2, "TCS", "Tata Consultancy Services", "Equity"),
    (3, "PARAG_PARIKH", "Parag Parikh Mutual Fund", "Mutual Fund"),
    (4, "GOVT_BOND", "Government Bond", "Fixed Income")
]

cursor.executemany("""
INSERT OR IGNORE INTO assets
(asset_id, symbol, asset_name, asset_type)
VALUES (?, ?, ?, ?)
""", assets)


# Add transactions
transactions = [
    (1, 1, 1, "2026-01-05", "BUY", 10, 1250),
    (2, 1, 2, "2026-01-10", "BUY", 5, 3200),
    (3, 1, 1, "2026-01-15", "BUY", 5, 1280),
    (4, 1, 2, "2026-01-20", "SELL", 2, 3300),
    (5, 1, 3, "2026-01-25", "BUY", 20, 150),
    (6, 1, 3, "2026-02-02", "BUY", 10, 155),
    (7, 1, 1, "2026-02-20", "BUY", 2, 1300)
]

cursor.executemany("""
INSERT OR IGNORE INTO transactions
(transaction_id, portfolio_id, asset_id, date,
 transaction_type, quantity, price)
VALUES (?, ?, ?, ?, ?, ?, ?)
""", transactions)


# Add market prices
market_prices = [
    (1, 1, "2026-02-28", 1320),
    (2, 2, "2026-02-28", 3350),
    (3, 3, "2026-02-28", 160),
    (4, 4, "2026-02-28", 1020)
]

cursor.executemany("""
INSERT OR IGNORE INTO market_prices
(price_id, asset_id, price_date, closing_price)
VALUES (?, ?, ?, ?)
""", market_prices)


connection.commit()

print("Sample data inserted successfully.")


Run:
python financial_queries.py
The INSERT OR IGNORE statements help avoid duplicate inserts when you rerun the script. For a production application, transaction ingestion should use explicit duplicate-detection rules and reliable transaction identifiers.
7. Run SQL queries
Add each query below to financial_queries.py, after the inserts. Run the file to see the result.
Query 1 — View all transactions
</>Python
cursor.execute("""
SELECT *
FROM transactions
""")

rows = cursor.fetchall()

for row in rows:
    print(row)

Query 2 — Retrieve BUY transactions
</>Python
cursor.execute("""
SELECT date, transaction_type, quantity, price
FROM transactions
WHERE transaction_type = 'BUY'
ORDER BY date
""")

for row in cursor.fetchall():
    print(row)


Query 3 — Calculate gross transaction value by symbol
</>SQL
SELECT
    a.symbol,
    SUM(t.quantity * t.price) AS gross_transaction_value
FROM transactions t
JOIN assets a
    ON t.asset_id = a.asset_id
GROUP BY a.symbol
ORDER BY gross_transaction_value DESC;


What this teaches: JOIN connects transactions to asset details; GROUP BY groups records by symbol; SUM calculates the total.
Query 4 — Calculate net quantity held
</>SQL
SELECT
    a.symbol,
    SUM(
        CASE
            WHEN t.transaction_type = 'BUY' THEN t.quantity
            WHEN t.transaction_type = 'SELL' THEN -t.quantity
            ELSE 0
        END
    ) AS net_quantity
FROM transactions t
JOIN assets a
    ON t.asset_id = a.asset_id
GROUP BY a.symbol;


This calculates net quantity from recorded BUY and SELL transactions. It does not calculate profit or current portfolio value.
Query 5 — Calculate current value using latest stored price
</>SQL
SELECT
    a.symbol,
    SUM(
        CASE
            WHEN t.transaction_type = 'BUY' THEN t.quantity
            WHEN t.transaction_type = 'SELL' THEN -t.quantity
            ELSE 0
        END
    ) AS net_quantity,
    mp.closing_price,
    SUM(
        CASE
            WHEN t.transaction_type = 'BUY' THEN t.quantity
            WHEN t.transaction_type = 'SELL' THEN -t.quantity
            ELSE 0
        END
    ) * mp.closing_price AS current_value
FROM transactions t
JOIN assets a
    ON t.asset_id = a.asset_id
JOIN market_prices mp
    ON mp.asset_id = a.asset_id
WHERE mp.price_date = '2026-02-28'
GROUP BY a.symbol, mp.closing_price;


This uses the sample prices dated February 28, 2026. In a real application, you would select the latest valid price for each asset and handle missing or stale prices.
Query 6 — Calculate portfolio value by asset type
</>SQL
 SELECT
    a.asset_type,
    SUM(
        CASE
            WHEN t.transaction_type = 'BUY' THEN t.quantity
            WHEN t.transaction_type = 'SELL' THEN -t.quantity
            ELSE 0
        END
    ) * mp.closing_price AS current_value
FROM transactions t
JOIN assets a
    ON t.asset_id = a.asset_id
JOIN market_prices mp
    ON mp.asset_id = a.asset_id
WHERE mp.price_date = '2026-02-28'
GROUP BY a.asset_type;


Query 7 — Find monthly transaction totals
</>SQL
SELECT
    substr(date, 1, 7) AS transaction_month,
    SUM(quantity * price) AS gross_transaction_value
FROM transactions
GROUP BY substr(date, 1, 7)
ORDER BY transaction_month;


This groups the records by year and month, such as 2026-01.
8. Connect SQL results to Pandas
Add this to financial_queries.py:
</>Python
import pandas as pd

query = """
SELECT
    a.symbol,
    a.asset_type,
    t.transaction_type,
    t.quantity,
    t.price,
    t.quantity * t.price AS transaction_value
FROM transactions t
JOIN assets a
    ON t.asset_id = a.asset_id
ORDER BY t.date
"""

df = pd.read_sql_query(query, connection)

print("\nTransactions loaded into Pandas:")
print(df)

print("\nTransaction value by asset type:")
print(
    df.groupby("asset_type")["transaction_value"]
    .sum()
)

df.to_csv(
    BASE_DIR / "sql_transaction_report.csv",
    index=False
)

print("\nPandas report exported.")

Interview point: SQL is useful for retrieving and aggregating data close to the database. Pandas is useful for further analysis, cleaning, transformations and preparing data for visualisation.
9. Day 2 interview questions
Try answering these aloud:
1.	What is the difference between a primary key and a foreign key?
2.	Why would you separate assets and transactions into different tables?
3.	What is database normalization?
4.	Explain INNER JOIN versus LEFT JOIN.
5.	What is the difference between WHERE and HAVING?
6.	Why do we use GROUP BY?
7.	How would you prevent duplicate financial transactions?
8.	How would you store historical market prices?
9.	How would you calculate net holdings from BUY and SELL records?
10.	Why should you not treat gross transaction value as portfolio profit?
10. Day 2 assignment
Complete these tasks using your database:
1.	Retrieve all transactions for RELIANCE.
2.	Calculate total BUY value for each symbol.
3.	Calculate net quantity held for each symbol.
4.	Find the asset with the highest net quantity.
5.	Calculate current value for each asset using the sample market prices.
6.	Group gross transaction value by month.
7.	Load one SQL query into Pandas and export its result to CSV.
Day 2 completion checklist
•	Created the SQLite database and four tables.
•	Added primary keys, foreign keys and constraints.
•	Inserted sample portfolio, asset, transaction and price records.
•	Practised SELECT, WHERE, JOIN, GROUP BY and ORDER BY.
•	Calculated net holdings and sample current values.
•	Loaded SQL results into Pandas.
•	Exported a report to CSV.
•	Answered the interview questions.
When you finish, send “Day 2 completed” or paste any error message. Next is Day 3 — Financial Markets and Investment Fundamentals, where we’ll cover equities, mutual funds, fixed income, NAV, returns and asset allocation.
