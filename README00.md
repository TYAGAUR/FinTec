# FinSight AI: 12-Day FinTech Learning Guide

## What this guide teaches

This is a 12-day, hands-on plan for learning how to build a real FinTech AI application.

By the end, you will build **FinSight AI**, an application that can:

- store portfolio, transaction and market-price data;
- calculate investment returns and risk;
- show interactive charts;
- read financial PDFs and Excel files;
- answer questions using portfolio data and uploaded documents;
- provide a secure API for a dashboard or other application.

Think of FinSight AI as a **smart investment information desk**:

1. A database remembers the portfolio.
2. Python performs the calculations.
3. Streamlit creates the screens.
4. FastAPI provides the API.
5. AI explains the data but does not create facts.
6. RAG finds answers inside uploaded reports.

> This project is for learning. It does not provide investment advice.

## Technologies

| Technology | Simple explanation |
|---|---|
| Python | The main programming language |
| Pandas | Works with rows and columns, like a programmable spreadsheet |
| NumPy | Performs fast numerical calculations |
| SQL | Stores and queries structured data |
| SQLAlchemy | Allows Python to work with a SQL database |
| Streamlit | Turns Python code into a web dashboard |
| Plotly | Creates interactive charts |
| FastAPI | Creates API endpoints |
| Pydantic | Checks API input and output data |
| OpenAI or Anthropic API | Cloud AI model providers |
| Ollama | Runs AI models on your own computer |
| RAG | Retrieves relevant document sections before asking an AI |
| FAISS or ChromaDB | Stores document embeddings for search |

## Suggested schedule

Spend about **3 hours per day**:

- 60 minutes learning;
- 90 minutes coding;
- 30 minutes reviewing interview questions.

| Day | Focus | Result |
|---|---|---|
| 1 | Python for financial data | Clean data and create reports |
| 2 | SQL and databases | Create a portfolio database |
| 3 | Financial markets | Understand core investments |
| 4 | Portfolio analytics | Calculate returns and risk |
| 5 | Dashboards | Build charts and filters |
| 6 | APIs and ETL | Import market data |
| 7 | PDF and Excel extraction | Convert documents into structured data |
| 8 | GPT, Claude and prompts | Create controlled AI analysis |
| 9 | RAG | Answer questions with document sources |
| 10 | FastAPI and local AI | Add endpoints and authentication |
| 11 | Integration | Connect every component |
| 12 | Interview practice | Demonstrate and explain the project |

## The big picture

```text
                    CSV / Excel / PDFs
                             |
                             v
      Streamlit UI ---> FastAPI Backend ---> SQL Database
                             |
                             +----------> Market-Data API
                             |
                             +----------> PDF/Excel Extractor
                             |
                             +----------> RAG / Vector Database
                                            |
                                            v
                                  GPT / Claude / Ollama
```

## Day 1: Python for financial data

Pandas is useful for data that has labels, rows and columns. NumPy is useful for arrays and mathematical calculations.

Create `transactions.csv`:

```csv
date,asset,symbol,transaction_type,quantity,price
2026-01-05,Equity,RELIANCE,BUY,10,1250
2026-01-10,Equity,TCS,BUY,5,3200
2026-01-15,Equity,RELIANCE,BUY,5,1280
2026-01-20,Equity,TCS,SELL,2,3300
```

### Learning goals

- load and clean CSV data;
- find missing values and duplicate rows;
- convert date strings into dates;
- calculate transaction values;
- group and summarize data.

### Example

```python
import pandas as pd

transactions = pd.read_csv("transactions.csv")
transactions["date"] = pd.to_datetime(transactions["date"])

transactions["value"] = (
    transactions["quantity"] * transactions["price"]
)

summary = transactions.groupby(["asset", "symbol"])[
    "value"
].sum()

print(transactions)
print(summary)
```

### Interview questions

- What is the difference between Pandas and NumPy?
- How do you handle missing financial data?
- What are `merge()`, `join()` and `concat()`?
- How would you validate a financial dataset?

**Deliverable:** a reusable Python script that cleans and summarizes financial data.

## Day 2: SQL and financial databases

A relational database keeps data separate and connects it using keys.

Example tables:

```text
users
portfolios
assets
transactions
market_prices
portfolio_holdings
```

### Table relationships

- one user can have many portfolios;
- one portfolio can contain many assets;
- an asset can have many transactions;
- a symbol can have many historical prices.

### Example query

```sql
SELECT
    a.asset_type,
    SUM(t.quantity * t.price) AS invested_amount
FROM transactions AS t
JOIN assets AS a ON a.asset_id = t.asset_id
GROUP BY a.asset_type;
```

### Important SQL concepts

- `PRIMARY KEY`: uniquely identifies a row;
- `FOREIGN KEY`: connects one table to another;
- `INDEX`: speeds up common searches;
- `INNER JOIN`: returns matching rows;
- `LEFT JOIN`: keeps every row from the left table.

**Deliverable:** a SQLite or PostgreSQL database for portfolios.

## Day 3: Financial markets

### Equities

An equity is a share of ownership in a company. Its price changes because buyers and sellers agree on different values.

### Mutual funds

A mutual fund pools money from many investors and invests it in several assets.

**NAV** means Net Asset Value: the value of one mutual-fund unit.

### Fixed income

Fixed-income investments, such as bonds, generally pay regular interest called a coupon and return the principal at maturity.

### Asset allocation

Asset allocation is the percentage of a portfolio in each investment category.

Example portfolio:

| Asset | Amount |
|---|---:|
| Equity | ₹4,00,000 |
| Mutual funds | ₹3,00,000 |
| Fixed income | ₹2,00,000 |
| Cash | ₹1,00,000 |
| **Total** | **₹10,00,000** |

```python
total = 10_00_000
allocation = {
    "Equity": 4_00_000 / total,
    "Mutual Funds": 3_00_000 / total,
    "Fixed Income": 2_00_000 / total,
    "Cash": 1_00_000 / total,
}

print({name: f"{share:.0%}" for name, share in allocation.items()})
```

### Essential terms

- **Diversification:** spreading investments across different assets;
- **Absolute return:** actual profit or loss;
- **Annualized return:** return expressed as a yearly rate;
- **Risk:** chance and size of losses;
- **Volatility:** how much prices move over time.

**Deliverable:** a beginner-friendly financial terms sheet.

## Day 4: Portfolio analytics

Create `portfolio_analytics.py` and implement these calculations:

```python
def calculate_current_value(quantity, current_price):
    return quantity * current_price


def calculate_absolute_return(investment, current_value):
    return current_value - investment


def calculate_return_percentage(investment, current_value):
    if investment == 0:
        raise ValueError("Investment cannot be zero")
    return (current_value - investment) / investment * 100


def calculate_asset_allocation(asset_values):
    total = sum(asset_values.values())
    if total == 0:
        raise ValueError("Total portfolio value cannot be zero")
    return {
        name: value / total * 100
        for name, value in asset_values.items()
    }
```

### CAGR

CAGR means Compound Annual Growth Rate. It represents a smooth yearly growth rate.

```text
CAGR = (ending value / beginning value)^(1 / years) - 1
```

### Volatility

Volatility measures how much returns change over time. Larger changes usually mean higher risk.

### Maximum drawdown

Maximum drawdown is the largest percentage drop from a previous peak to a later low.

Example formula:

```text
Drawdown = (current value - previous peak) / previous peak
```

**Deliverable:** a reusable portfolio analytics engine.

## Day 5: Streamlit and Plotly dashboards

The dashboard should show:

- total portfolio value;
- invested amount;
- absolute return;
- percentage return;
- asset allocation;
- historical portfolio performance;
- asset-wise performance;
- transaction history;
- date and asset filters.

### Basic Streamlit structure

```python
import streamlit as st

st.set_page_config(
    page_title="FinSight AI",
    layout="wide",
)

st.title("FinSight AI")

total_value = 1_250_000
invested = 1_000_000
profit = total_value - invested

col1, col2, col3 = st.columns(3)
col1.metric("Portfolio Value", f"₹{total_value:,}")
col2.metric("Invested", f"₹{invested:,}")
col3.metric("Profit", f"₹{profit:,}")
```

Use Plotly for interactive line, bar, pie and area charts.

**Deliverable:** the first working FinSight dashboard.

## Day 6: Financial APIs and ETL

ETL means **Extract, Transform, Load**:

1. extract data from an API;
2. transform it into a consistent format;
3. load it into the database.

### Pipeline example

```python
import os
import requests


def fetch_market_data(symbol):
    url = f"https://example-provider.test/prices/{symbol}"
    headers = {"Authorization": f"Bearer {os.environ['MARKET_API_KEY']}"}

    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()
    return response.json()


def validate_market_data(data):
    required_fields = {"symbol", "date", "close"}
    return required_fields.issubset(data)


def transform_market_data(data):
    return {
        "symbol": data["symbol"].upper(),
        "date": data["date"],
        "close": float(data["close"]),
    }
```

Never put an API key directly in source code or GitHub. Use environment variables.

Handle:

- network failures;
- invalid JSON;
- missing values;
- rate limits;
- duplicate records;
- changed API formats.

**Deliverable:** a validated market-data ingestion pipeline.

## Day 7: Financial document extraction

Financial PDFs are hard to read because they may contain:

- tables split across pages;
- text arranged in columns;
- images instead of text;
- inconsistent labels;
- scanned pages.

Your extractor can read a sample statement and return structured JSON:

```json
{
  "company": "ABC Limited",
  "period": "FY2025",
  "revenue": 1000000,
  "net_profit": 150000,
  "total_assets": 2500000,
  "total_liabilities": 900000
}
```

Useful Python packages include:

- `pypdf` or `pdfplumber` for PDFs;
- `openpyxl` for Excel;
- OCR tools for scanned PDF pages.

For every extracted number:

1. keep the source page or worksheet;
2. validate units and currency;
3. check totals when possible;
4. mark uncertain values for review.

**Deliverable:** a PDF/Excel extraction service that returns JSON.

## Day 8: GPT, Claude and prompt engineering

An LLM is not a calculator. It can explain text and produce structured writing, but it may hallucinate numbers.

Safer design:

1. calculate metrics in Python;
2. send verified values to the model;
3. tell the model to use only those values;
4. ask for JSON;
5. validate the JSON with Pydantic;
6. show missing data clearly.

### Example system prompt

```text
You are a financial data analysis assistant.

Analyse only the portfolio data provided.
Do not invent prices, percentages or metrics.
Clearly distinguish facts from observations.
If information is missing, say that it is unavailable.

Return valid JSON containing:
- summary
- allocation
- performance
- data_quality_warnings
- observations
```

Create a provider abstraction so the application can switch between GPT and Claude without rewriting the rest of the system.

**Deliverable:** a controlled financial-analysis service with structured output.

## Day 9: RAG and natural-language questions

RAG means **Retrieval-Augmented Generation**.

Instead of asking an AI everything it remembers, RAG:

1. splits documents into chunks;
2. converts chunks into embeddings;
3. searches for chunks relevant to a question;
4. sends the relevant chunks to the AI;
5. asks the AI to answer using those chunks.

### SQL vs. RAG

| Question | Use |
|---|---|
| "What is my total equity allocation?" | SQL and Python calculations |
| "What is the net profit in the FY2025 report?" | RAG over the uploaded report |
| "Summarize all uploaded reports" | RAG |
| "Which document contains this number?" | RAG source attribution |

Every answer should include:

- a source document;
- a source page or section;
- the confidence or missing-information status.

**Deliverable:** a question-answer assistant connected to both SQL and uploaded documents.

## Day 10: FastAPI, authentication and Ollama

FastAPI provides HTTP endpoints. Pydantic validates request and response data.

Example endpoints:

```text
GET  /portfolio
GET  /portfolio/performance
GET  /portfolio/allocation
POST /documents/upload
POST /ai/analyze
POST /ai/ask
GET  /reports/summary
```

### Security basics

- store credentials in environment variables;
- require authenticated users;
- restrict each user to their own portfolios;
- validate uploaded files;
- limit upload size;
- use HTTPS in production;
- never log passwords or API keys;
- do not send confidential data to an external model unless explicitly approved.

Ollama can run compatible local models on your computer. This can improve confidentiality but may require more RAM and storage.

Cloud models are usually easier to scale. Local models give you more control over where data is processed.

**Deliverable:** a secured FastAPI backend and a local Ollama experiment.

## Day 11: Finish the integrated application

Connect these pieces:

1. Streamlit dashboard;
2. FastAPI business logic;
3. SQL database;
4. market-data API;
5. PDF/Excel extraction;
6. RAG document search;
7. GPT, Claude or Ollama;
8. authentication;
9. reports and logging.

### Testing checklist

- [ ] import and validate CSV/Excel data;
- [ ] reject duplicate transactions;
- [ ] calculate portfolio metrics;
- [ ] show dashboard charts;
- [ ] upload a financial PDF;
- [ ] extract financial fields;
- [ ] ask a question about the PDF;
- [ ] ask a question about SQL portfolio data;
- [ ] show source attribution;
- [ ] test login and access restrictions;
- [ ] confirm secrets do not appear in logs or Git.

**Deliverable:** a tested FinSight AI repository with README documentation.

## Day 12: Mock interview

| Round | Topics | Time |
|---|---|---:|
| 1 | Python, Pandas, NumPy, SQL | 25 min |
| 2 | Financial markets and analytics | 20 min |
| 3 | Streamlit, Plotly, APIs and ETL | 20 min |
| 4 | GPT, Claude, RAG and prompts | 25 min |
| 5 | FastAPI, security and Ollama | 20 min |
| Presentation | Architecture and demo | 10 min |

### Final practice questions

1. Explain your experience with Python and financial data.
2. How would you build an AI application for financial analysis?
3. How do you calculate portfolio returns?
4. How would you combine equity and mutual-fund holdings?
5. How do you extract financial data from PDF statements?
6. How would you connect an AI model to financial data?
7. How would you build a natural-language portfolio interface?
8. How does RAG work for financial reports?
9. How would you run a model locally with Ollama?
10. How would you protect confidential financial information?

## 15-minute architecture explanation

Use this structure:

1. **Problem:** investment data is spread across CSV, SQL, APIs and documents.
2. **Users:** investors or analysts need a consolidated view.
3. **Frontend:** Streamlit shows KPIs and interactive charts.
4. **Backend:** FastAPI validates requests and applies business rules.
5. **Database:** SQL stores users, portfolios, assets, transactions and prices.
6. **Data ingestion:** Python extracts and validates market and document data.
7. **Analytics:** Python calculates allocation, returns, CAGR, volatility and drawdown.
8. **Documents:** RAG retrieves relevant financial-report chunks.
9. **AI:** GPT, Claude or Ollama explains verified data and asks for missing values.
10. **Security:** authentication, access control, environment variables and data logging limits.

## Common mistakes to avoid

- mixing units such as rupees and lakhs;
- comparing an investment amount with a market value;
- using an average instead of a weighted portfolio return;
- trusting extracted PDF numbers without checking them;
- letting an AI calculate or invent financial values;
- committing API keys or passwords;
- treating an example response as real financial advice;
- claiming a feature works before testing it;
- presenting FinSight as already built if it is only a plan.

## Final checklist

### Skills

- [ ] understand equities, mutual funds and fixed income;
- [ ] clean financial data with Python;
- [ ] query portfolio data with SQL;
- [ ] calculate returns, CAGR and volatility;
- [ ] build a Streamlit and Plotly dashboard;
- [ ] integrate a permitted market-data source;
- [ ] extract fields from PDF and Excel files;
- [ ] integrate a GPT or Claude API;
- [ ] build a RAG document assistant;
- [ ] create FastAPI endpoints and authentication;
- [ ] run a basic Ollama experiment;
- [ ] demo the complete FinSight AI application.

### Demo

Prepare to show:

- importing a CSV;
- viewing a transaction table;
- calculating a portfolio metric;
- filtering a dashboard;
- uploading a financial document;
- asking an AI question;
- showing the source for an answer;
- explaining authentication and security;
- explaining the system architecture.
