#Query 1 — View all transactions

cursor.execute("""
SELECT *
FROM transactions
""")

rows = cursor.fetchall()

for row in rows:
    print(row)


#Query 2 — Retrieve BUY transactions

cursor.execute("""
SELECT date, transaction_type, quantity, price
FROM transactions
WHERE transaction_type = 'BUY'
ORDER BY date
""")

for row in cursor.fetchall():
    print(row)

#Query 3 — Calculate gross transaction value by symbol

SELECT
    a.symbol,
    SUM(t.quantity * t.price) AS gross_transaction_value
FROM transactions t
JOIN assets a
    ON t.asset_id = a.asset_id
GROUP BY a.symbol
ORDER BY gross_transaction_value DESC;

#Query 4 — Calculate net quantity held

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


#Query 5 — Calculate current value using latest stored price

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


#Query 6 — Calculate portfolio value by asset type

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


#Query 7 — Find monthly transaction totals

SELECT
    substr(date, 1, 7) AS transaction_month,
    SUM(quantity * price) AS gross_transaction_value
FROM transactions
GROUP BY substr(date, 1, 7)
ORDER BY transaction_month;

#Connect SQL results to Pandas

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

