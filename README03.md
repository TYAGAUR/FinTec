# Day 3: Financial Markets and Investment Fundamentals

## What you will learn

This lesson introduces three common kinds of investments and shows how to summarize them with Python. Imagine a portfolio as a basket containing different investments. You will learn how to describe what is in the basket, estimate its current value using sample prices, and see what percentage belongs to each investment type.

This is educational material, not investment advice. The lesson's data is fictional.

## Investment terms in plain language

| Term | Simple explanation |
|---|---|
| Equity / stock | A small ownership share in a company |
| Mutual fund | Money collected from investors and invested together |
| NAV | The value of one mutual-fund unit |
| Fixed income | A loan-like investment, such as a bond, with stated payment terms |
| Coupon | A bond's stated interest-payment terms |
| Maturity | The date when a bond's principal is due to be repaid |
| Portfolio | A collection of investments |
| Allocation | The percentage of the portfolio's value in each category |
| Diversification | Spreading investments across different assets or exposures |
| Return | How an investment's value and income changed over a period |

A bond's coupon is not automatically its total return. Prices, payment timing, fees, taxes and other cash flows can affect the real result. Diversification may reduce the effect of one investment doing badly, but it cannot remove all risk.

## The calculations you will practise

- **Market value** = quantity of shares or units multiplied by the current price or NAV.
- **Simple price return** = (ending value - beginning value) divided by beginning value, then multiplied by 100.
- **Allocation percentage** = category market value divided by total portfolio market value, then multiplied by 100.

The lesson's simple return example leaves out some real-world details. For example, deposits and withdrawals at different times need a calculation that accounts for cash-flow timing.

## Three-hour study plan

| Time | Activity |
|---:|---|
| 40 minutes | Learn the main investment types |
| 30 minutes | Study allocation and diversification |
| 40 minutes | Practise basic returns |
| 45 minutes | Build and run the Python portfolio summary |
| 25 minutes | Answer the interview questions and review |

## Run the Python exercise

Create a folder named `Day03_Financial_Markets`, save the original example as `portfolio_summary.py`, and run it from the VS Code terminal:

```powershell
python -m pip install pandas
python .\portfolio_summary.py
```

The script uses fictional example data and saves `portfolio_summary.csv` and `asset_allocation.csv` in the folder from which you run the script.

## How to study

1. Read one section at a time and explain each new term in your own words.
2. Run the provided Python example without changing it first.
3. Look at the calculated market value, profit/loss and allocation for each holding.
4. Try the assignment, then check whether the allocation percentages total about 100%.
5. Practise explaining why sample calculations are not the same as investment advice or a full real-world return calculation.

The original lesson and its code example are preserved below unchanged.

Day 3 — Financial Markets and Investment Fundamentals
Today’s goal: Understand the financial instruments your FinTech role may work with, and represent them clearly in Python.
Study time: 3 hours
Today’s focus: Equities, mutual funds, fixed income, portfolio allocation, and basic returns.
This is educational material—not investment advice. The examples use fictional data.
1. Three-hour schedule
Time	Activity
0:00–0:40	Learn the main investment types
0:40–1:10	Understand portfolio allocation and diversification
1:10–1:50	Calculate basic investment returns
1:50–2:35	Complete the Python exercise
2:35–3:00	Interview questions and review
2. Financial instruments
Equities (stocks)
An equity represents ownership in a company.
Key terms:
•	Share price: Price of one share.
•	Quantity: Number of shares held.
•	Market value: quantity × current share price
•	Capital gain/loss: Difference between selling value and purchase cost.
•	Dividend: A distribution a company may make to shareholders; it is not guaranteed.
Example: If you hold 10 shares priced at ₹150 each, their market value is ₹1,500.
Mutual funds
A mutual fund pools money from investors and invests according to its stated strategy.
Key terms:
•	NAV (Net Asset Value): Per-unit value of the fund.
•	Units held: Number of fund units owned.
•	Market value: units held × current NAV
•	Expense ratio: Annual fund operating expenses expressed as a percentage of assets. It reduces returns over time.
Example: 20 units at an NAV of ₹125 have a value of ₹2,500.
Fixed income
Fixed-income instruments include bonds and other debt investments. Their terms may specify interest payments and repayment of principal, but payments and repayment can carry risk.
Key terms:
•	Face value: Principal amount stated on the instrument.
•	Coupon: Interest payment terms, often expressed as an annual percentage.
•	Maturity: Date when principal is due to be repaid.
•	Yield: A return measure that depends on price, cash flows, and timing.
Example: A bond with a face value of ₹1,000 and a 6% annual coupon has a stated annual coupon of ₹60, assuming the coupon is paid annually. This does not mean its total investment return is necessarily 6%.
3. Portfolio allocation and diversification
A portfolio is a collection of investments. Asset allocation describes how its value is distributed across categories, such as equities, mutual funds, and fixed income.
For each category:
\[ \text{Allocation \%} = \frac{\text{Category market value}}{\text{Total portfolio market value}} \times 100 \]
 
Example:
Asset type	Market value	Allocation
Equities	₹6,000	60%
Mutual funds	₹2,500	25%
Fixed income	₹1,500	15%
Total	₹10,000	100%
Diversification means spreading investments across different assets or exposures. It can reduce the impact of a single investment performing poorly, but it does not eliminate risk.
4. Basic return calculations
Holding-period return
A simple price-based return is:
\[ \text{Return \%} = \frac{\text{Ending value} - \text{Beginning value}} {\text{Beginning value}} \times 100 \]
If an investment rises from ₹1,000 to ₹1,100:
\[ \frac{1100-1000}{1000}\times100 = 10\% \]
 
This calculation excludes dividends, interest, fees, taxes, and cash flows occurring during the period.
Return including cash income
If an investment begins at ₹1,000, ends at ₹1,080, and paid ₹20 in income:
\[ \text{Return \%} = \frac{1080 + 20 - 1000}{1000}\times100 = 10\% \]
 
For multiple deposits or withdrawals at different times, this simple formula may not be appropriate. You would need a method that accounts for the timing and size of cash flows.
5. Python exercise — Build a small portfolio summary
Create a folder named Day03_Financial_Markets and a file named portfolio_summary.py.
Paste and run:
</>Python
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

What to observe
•	current_value is quantity multiplied by current price.
•	profit_loss includes the example income amount.
•	return_pct compares profit/loss with the original purchase value.
•	allocation_pct shows each holding’s share of total current market value.
•	The code saves two CSV reports in the same folder as the script.
Important: The bond’s income is a simplified example amount, not a complete bond-return calculation.
6. Your assignment
Modify the script to:
1.	Add one more equity holding.
2.	Add one mutual fund with a different NAV.
3.	Add a column called investment_risk with values such as Low, Medium, or High—these are labels for this exercise, not formal risk ratings.
4.	Print the portfolio’s total purchase value and total profit/loss.
5.	Check that the allocation percentages add up to approximately 100%.
7. Interview practice
Try answering these aloud in your own words:
1.	What is the difference between a stock and a mutual fund?
2.	What does NAV represent?
3.	How is a bond coupon different from a bond’s yield?
4.	What is asset allocation?
5.	Why might diversification help manage risk?
6.	How would you calculate the current market value of a portfolio?
7.	What is the difference between price return and total return?
8.	Why can a simple return formula be misleading when there are deposits or withdrawals during the period?
8. Day 3 completion checklist
•	I can explain equities, mutual funds, and fixed income.
•	I understand NAV, coupon, and maturity.
•	I can calculate market value and allocation percentage.
•	I can explain the limits of a simple return calculation.
•	My Python script runs and creates both CSV reports.
•	I can answer at least five interview questions without reading.
When you’re ready, send “Day 3 completed” or paste any error. Next is Day 4 — Portfolio Analytics and Performance Metrics.
