import pandas as pd

portfolio = pd.DataFrame([
    {
        "asset": "ABC Equity",
        "asset_type": "Equity",
        "quantity": 10,
        "purchase_price": 120,
        "current_price": 150,
        "income": 0
    },
    {
        "asset": "Index Fund",
        "asset_type": "Mutual Fund",
        "quantity": 20,
        "purchase_price": 110,
        "current_price": 125,
        "income": 0
    },
    {
        "asset": "Sample Bond",
        "asset_type": "Fixed Income",
        "quantity": 2,
        "purchase_price": 1000,
        "current_price": 1000,
        "income": 60
    }
])

portfolio["purchase_value"] = (
    portfolio["quantity"] * portfolio["purchase_price"]
)

portfolio["current_value"] = (
    portfolio["quantity"] * portfolio["current_price"]
)

portfolio["profit_loss"] = (
    portfolio["current_value"]
    + portfolio["income"]
    - portfolio["purchase_value"]
)

portfolio["return_pct"] = (
    portfolio["profit_loss"]
    / portfolio["purchase_value"]
    * 100
)

total_value = portfolio["current_value"].sum()

portfolio["allocation_pct"] = (
    portfolio["current_value"] / total_value * 100
)

print("\nPortfolio details:")
print(portfolio.round(2))

print("\nTotal current market value:")
print(round(total_value, 2))

print("\nAllocation by asset type:")
allocation = (
    portfolio.groupby("asset_type")["current_value"]
    .sum()
    .reset_index()
)

allocation["allocation_pct"] = (
    allocation["current_value"] / total_value * 100
)

print(allocation.round(2))

portfolio.to_csv("portfolio_summary.csv", index=False)
allocation.to_csv("asset_allocation.csv", index=False)

print("\nReports saved.")