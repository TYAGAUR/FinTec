# Day 4: Portfolio Analytics and Performance Metrics

## What you will learn

This lesson turns a small list of investments into a portfolio report. Think of it like checking a basket of items: what each item is worth today, how much its value changed, what share of the basket it represents, and how much the total values moved over time.

The data is fictional and the calculations are for learning, not investment advice.

## Metrics in plain language

| Metric | Simple meaning |
|---|---|
| Purchase value | What you originally paid for the units you hold |
| Market value | What those units are worth at the current example price |
| Profit/loss | Market value plus included income, minus purchase value |
| Return percentage | Profit/loss compared with the purchase value |
| Allocation | The percentage of the whole portfolio represented by a holding or category |
| Daily return | The percentage change from one day's value to the previous day's value |
| Volatility | How much periodic returns have varied in the past |
| Drawdown | How far the value has fallen from an earlier high |
| Maximum drawdown | The largest peak-to-later-low decline in the selected period |

## The main formulas

- **Market value** = quantity multiplied by current price.
- **Profit/loss** = ending value minus purchase value; add income when the example includes it.
- **Return percentage** = profit/loss divided by purchase value, multiplied by 100.
- **Allocation percentage** = holding or category market value divided by total market value, multiplied by 100.
- **Daily return** = today's value minus yesterday's value, divided by yesterday's value.
- **Drawdown** compares the current value with the highest value reached so far.

The lesson annualizes daily volatility using the common assumption of 252 trading days in a year. Historical volatility describes what happened in the sample; it does not predict what will happen next. A simple return formula also needs extra care when deposits or withdrawals happen during the measurement period.

## Three-hour study plan

| Time | Activity |
|---:|---|
| 35 minutes | Understand portfolio value, profit/loss and returns |
| 30 minutes | Study allocation and concentration |
| 30 minutes | Learn volatility and drawdown basics |
| 50 minutes | Build and run the analytics script |
| 35 minutes | Practise interview questions and assignments |

## Run the exercise

Create a folder named `Day04_Portfolio_Analytics`, save the original example as `portfolio_analytics.py`, then run these commands in the VS Code terminal:

```powershell
python -m pip install pandas numpy matplotlib
python .\portfolio_analytics.py
```

The script prints metrics, creates two CSV reports and saves chart images. Matplotlib may open chart windows; close each window to let the script continue.

## How to study

1. Read the metric descriptions, then find where each one is calculated in the original code.
2. Before running it, try to predict the market value and allocation for one holding.
3. Run the program and compare the output with your prediction.
4. Complete the assignment and check that allocations add up to about 100%.
5. Practise explaining why past volatility is not a forecast and why simple returns can be misleading when cash flows occur.

The original lesson and its code example are preserved below unchanged.

Day 4 — Portfolio Analytics and Performance Metrics
Goal: Build on Day 3’s portfolio data to calculate performance, allocation, and basic risk measures.
Study time: 3 hours
Tools: Python, Pandas, Matplotlib
Use fictional data only. These calculations are for learning, not investment advice.
1. Three-hour plan
Time	Topic
0:00–0:35	Portfolio value, profit/loss, and returns
0:35–1:05	Allocation and concentration
1:05–1:35	Volatility and drawdown basics
1:35–2:25	Build a Python portfolio analytics script
2:25–3:00	Interview practice and assignment
2. Core metrics
Portfolio market value
For each holding:
\[ \text{Market value}=\text{Quantity}\times\text{Current price} \]
 
Portfolio market value is the sum of all holding values.
Profit/loss and return
For a simple holding with no intervening cash flows:
\[ \text{P/L}=\text{Ending value}-\text{Purchase value} \]
\[ \text{Return \%}=\frac{\text{P/L}}{\text{Purchase value}}\times100 \]
 
If dividends or interest are included, add that income to the ending value before calculating the return. This is still a simplified calculation; deposits and withdrawals at different times require cash-flow-aware methods.
Allocation
\[ \text{Allocation \%}=\frac{\text{Holding market value}}{\text{Total portfolio value}}\times100 \]
 
Allocation helps describe where the portfolio is concentrated. It does not, by itself, measure risk.
Daily return
For a series of daily prices:
\[ r_t=\frac{P_t-P_{t-1}}{P_{t-1}} \]
 
Volatility	A common simple measure of historical volatility is the standard deviation of periodic returns. Annualizing daily volatility often uses:
\[ \text{Annualized volatility}=\text{Daily return standard deviation}\times\sqrt{252} \]
 
This convention assumes approximately 252 trading days per year. Historical volatility describes past price movement; it does not guarantee future risk.
Drawdown
Drawdown measures the decline from a previous peak:
\[ \text{Drawdown}=\frac{\text{Current value}-\text{Previous peak}}{\text{Previous peak}} \]
 
The most negative drawdown over a period is called maximum drawdown.
3. Build the analytics script
Create a folder named Day04_Portfolio_Analytics and a file named portfolio_analytics.py.
Install packages in your VS Code terminal if needed:
python -m pip install pandas numpy matplotlib
Paste this complete code:
</>Python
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

Check your output
Your script should:
•	Print holding-level and portfolio-level metrics.
•	Print allocation by asset type.
•	Calculate daily volatility, annualized volatility, and maximum drawdown.
•	Save holding_metrics.csv and asset_allocation.csv.
•	Save two chart images.
The sample daily values are deliberately small and fictional. The volatility and drawdown results are illustrative, not forecasts.
4. Assignment
Extend the script:
1.	Add a fourth holding.
2.	Add a sector column to the holdings.
3.	Calculate allocation by sector.
4.	Print the largest holding by market value.
5.	Calculate and print the average daily return.
6.	Explain in a comment why historical volatility is not a prediction.
Stretch task: Create a line chart of drawdown using the drawdowns series.
5. Interview questions
Try answering these without reading:
1.	What is the difference between market value and purchase value?
2.	How do you calculate portfolio return?
3.	What does allocation tell an analyst?
4.	What is volatility, and what does it fail to tell you?
5.	What is maximum drawdown?
6.	Why might a portfolio’s return differ from the return of one of its holdings?
7.	Why do cash deposits and withdrawals complicate return calculations?
8.	What does annualizing daily volatility assume?
6. Completion checklist
•	I can calculate market value, profit/loss, and return.
•	I can calculate allocation by holding and asset type.
•	I understand daily returns, volatility, and drawdown.
•	The Python script runs without errors.
•	Both CSV reports and both charts are saved.
•	I can explain at least five interview questions.
When you finish, send “Day 4 completed” or paste any error. Next is Day 5 — Streamlit and Plotly Financial Dashboard.
