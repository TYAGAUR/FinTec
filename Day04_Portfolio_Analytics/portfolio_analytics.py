import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Fictional holdings: quantity, purchase price, current price, and income
holdings = pd.DataFrame([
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

# Holding-level metrics
holdings["purchase_value"] = (
    holdings["quantity"] * holdings["purchase_price"]
)

holdings["market_value"] = (
    holdings["quantity"] * holdings["current_price"]
)

holdings["profit_loss"] = (
    holdings["market_value"]
    + holdings["income"]
    - holdings["purchase_value"]
)

holdings["return_pct"] = (
    holdings["profit_loss"]
    / holdings["purchase_value"]
    * 100
)

# Portfolio-level metrics
total_purchase_value = holdings["purchase_value"].sum()
total_market_value = holdings["market_value"].sum()
total_income = holdings["income"].sum()
total_profit_loss = holdings["profit_loss"].sum()

portfolio_return_pct = (
    total_profit_loss / total_purchase_value * 100
)

holdings["allocation_pct"] = (
    holdings["market_value"] / total_market_value * 100
)

print("\nHOLDING METRICS")
print(holdings.round(2).to_string(index=False))

print("\nPORTFOLIO SUMMARY")
print(f"Purchase value: ₹{total_purchase_value:,.2f}")
print(f"Market value:   ₹{total_market_value:,.2f}")
print(f"Income:         ₹{total_income:,.2f}")
print(f"Profit/Loss:    ₹{total_profit_loss:,.2f}")
print(f"Return:         {portfolio_return_pct:.2f}%")

# Allocation by asset type
allocation = (
    holdings.groupby("asset_type", as_index=False)["market_value"]
    .sum()
)

allocation["allocation_pct"] = (
    allocation["market_value"] / total_market_value * 100
)

print("\nALLOCATION BY ASSET TYPE")
print(allocation.round(2).to_string(index=False))

# Fictional daily portfolio values for risk metrics
daily_values = pd.Series(
    [10000, 10100, 9950, 10300, 10200, 10500, 9900, 10700],
    name="portfolio_value"
)

daily_returns = daily_values.pct_change().dropna()

daily_volatility = daily_returns.std()
annualized_volatility = daily_volatility * np.sqrt(252)

running_peak = daily_values.cummax()
drawdowns = (daily_values - running_peak) / running_peak
maximum_drawdown = drawdowns.min()

print("\nBASIC RISK METRICS")
print(f"Daily volatility: {daily_volatility:.4f}")
print(f"Annualized volatility: {annualized_volatility:.2%}")
print(f"Maximum drawdown: {maximum_drawdown:.2%}")

# Save reports
holdings.to_csv("holding_metrics.csv", index=False)
allocation.to_csv("asset_allocation.csv", index=False)

# Plot allocation
plt.figure(figsize=(8, 5))
plt.bar(allocation["asset_type"], allocation["allocation_pct"])
plt.title("Portfolio Allocation by Asset Type")
plt.xlabel("Asset Type")
plt.ylabel("Allocation (%)")
plt.tight_layout()
plt.savefig("portfolio_allocation.png")
plt.show()

# Plot portfolio values and drawdown
plt.figure(figsize=(8, 5))
plt.plot(daily_values.index, daily_values.values, marker="o")
plt.title("Fictional Portfolio Value")
plt.xlabel("Observation")
plt.ylabel("Portfolio Value (₹)")
plt.tight_layout()
plt.savefig("portfolio_value.png")
plt.show()

print("\nReports and charts saved.")