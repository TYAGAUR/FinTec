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