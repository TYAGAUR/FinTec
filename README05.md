# Day 5: Build a Financial Dashboard with Streamlit and Plotly

## What you will build

You will make a small website that displays a fictional investment portfolio. Streamlit builds the page using Python, Pandas works with the table of holdings, and Plotly draws interactive charts.

The dashboard shows:

- the portfolio's total market value and purchase value;
- profit or loss and a simplified return;
- a pie chart showing how value is split across asset types;
- a bar chart comparing individual holdings;
- a filter to choose which asset types to view;
- a table and a button to download the filtered rows as a CSV file.

The example data is fictional. It is for learning, not investment advice.

## Tools in simple terms

| Tool | What it does |
|---|---|
| Python | Runs the dashboard's instructions |
| Pandas | Stores and calculates information in table form |
| Streamlit | Turns Python into an interactive web page |
| Plotly | Creates charts you can explore |
| CSV | A plain-text spreadsheet format for data downloads |

## How to read the main numbers

- **Purchase value** = quantity multiplied by purchase price.
- **Market value** = quantity multiplied by current sample price.
- **Profit/loss** = market value plus example income minus purchase value.
- **Simple return** = profit/loss divided by purchase value, multiplied by 100.

This simple return leaves out taxes, fees and the timing of deposits or withdrawals. The dashboard's metric cards always show the whole portfolio. The charts and table change when you filter asset types. This is intentional: it lets you compare the overall portfolio with a selected portion.

## Create and run the project

Create a folder named `Day05_Financial_Dashboard` and put `app.py` and `requirements.txt` inside it. Add these package names to `requirements.txt`:

```text
streamlit
pandas
plotly
```

In the VS Code terminal, move into that folder, install the packages and start the app:

```powershell
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Streamlit should open a browser tab. If it does not, open the local address printed in the terminal.

## Try the dashboard

1. Check that the four metric cards appear.
2. Select and deselect asset types in the sidebar.
3. See how the charts and table respond.
4. Try clearing the filter and check the empty-state messages.
5. Download the filtered holdings as a CSV file.
6. Try the assignment by adding a fictional holding and another filter or chart.

## How to study

Read one part of the code at a time: sample data, calculations, filters, cards, charts, table and download button. Try to explain what each part contributes to the page. When you change the data, check that the displayed totals still make sense.

The original lesson and its code example are preserved below unchanged.

Day 5 — Build a Financial Dashboard with Streamlit and Plotly
Goal: Turn the portfolio analytics from Days 3–4 into an interactive dashboard that displays holdings, portfolio value, returns, and asset allocation.
Study time: 3 hours
Tools: Python, Pandas, Streamlit, Plotly
Data: Fictional sample holdings—no live market data.
1. Three-hour schedule
Time	Activity
0:00–0:30	Learn Streamlit and dashboard structure
0:30–1:00	Prepare portfolio data and metrics
1:00–2:10	Build the dashboard
2:10–2:35	Add filters and charts
2:35–3:00	Test and answer interview questions
2. Create the project
In VS Code, create this folder and files:
Day05_Financial_Dashboard/
│
├── app.py
└── requirements.txt
In requirements.txt, add:
streamlit
pandas
plotly
Install the packages in the VS Code terminal:
python -m pip install -r requirements.txt
3. Build app.py
Paste this complete code:
</>Python
import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(
    page_title="FinSight Portfolio Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("FinSight — Portfolio Analytics")
st.caption("Educational dashboard using fictional portfolio data.")

# Fictional sample holdings
data = [
    {
        "asset": "ABC Equity",
        "asset_type": "Equity",
        "sector": "Technology",
        "quantity": 10,
        "purchase_price": 120,
        "current_price": 150,
        "income": 0
    },
    {
        "asset": "XYZ Equity",
        "asset_type": "Equity",
        "sector": "Healthcare",
        "quantity": 8,
        "purchase_price": 200,
        "current_price": 190,
        "income": 10
    },
    {
        "asset": "Index Fund",
        "asset_type": "Mutual Fund",
        "sector": "Diversified",
        "quantity": 20,
        "purchase_price": 110,
        "current_price": 125,
        "income": 0
    },
    {
        "asset": "Sample Bond",
        "asset_type": "Fixed Income",
        "sector": "Government",
        "quantity": 2,
        "purchase_price": 1000,
        "current_price": 1000,
        "income": 60
    }
]

df = pd.DataFrame(data)

# Calculate metrics
df["purchase_value"] = df["quantity"] * df["purchase_price"]
df["market_value"] = df["quantity"] * df["current_price"]

df["profit_loss"] = (
    df["market_value"] + df["income"] - df["purchase_value"]
)

df["return_pct"] = (
    df["profit_loss"] / df["purchase_value"] * 100
)

total_market_value = df["market_value"].sum()
total_purchase_value = df["purchase_value"].sum()
total_profit_loss = df["profit_loss"].sum()

portfolio_return = (
    total_profit_loss / total_purchase_value * 100
    if total_purchase_value else 0
)

df["allocation_pct"] = (
    df["market_value"] / total_market_value * 100
    if total_market_value else 0
)

# Sidebar filters
st.sidebar.header("Filters")

asset_types = sorted(df["asset_type"].unique())

selected_types = st.sidebar.multiselect(
    "Select asset types",
    options=asset_types,
    default=asset_types
)

filtered_df = df[df["asset_type"].isin(selected_types)]

# Portfolio-wide metrics remain based on all holdings.
# Filtered charts and table use the selected asset types.
col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Portfolio Market Value",
    f"₹{total_market_value:,.2f}"
)

col2.metric(
    "Purchase Value",
    f"₹{total_purchase_value:,.2f}"
)

col3.metric(
    "Profit / Loss",
    f"₹{total_profit_loss:,.2f}"
)

col4.metric(
    "Simple Return",
    f"{portfolio_return:.2f}%"
)

st.divider()

left_col, right_col = st.columns(2)

with left_col:
    st.subheader("Allocation by Asset Type")

    allocation = (
        filtered_df.groupby("asset_type", as_index=False)["market_value"]
        .sum()
    )

    if not allocation.empty:
        allocation_chart = px.pie(
            allocation,
            names="asset_type",
            values="market_value",
            hole=0.4,
            title="Market Value Distribution"
        )
        st.plotly_chart(allocation_chart, use_container_width=True)
    else:
        st.info("Select at least one asset type to display the chart.")

with right_col:
    st.subheader("Market Value by Holding")

    if not filtered_df.empty:
        value_chart = px.bar(
            filtered_df,
            x="asset",
            y="market_value",
            color="asset_type",
            title="Current Market Value"
        )
        st.plotly_chart(value_chart, use_container_width=True)
    else:
        st.info("Select at least one asset type to display the chart.")

st.subheader("Holdings Table")

display_columns = [
    "asset",
    "asset_type",
    "quantity",
    "purchase_price",
    "current_price",
    "purchase_value",
    "market_value",
    "profit_loss",
    "return_pct",
    "allocation_pct"
]

st.dataframe(
    filtered_df[display_columns].round(2),
    use_container_width=True,
    hide_index=True
)

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download filtered holdings as CSV",
    data=csv_data,
    file_name="filtered_portfolio.csv",
    mime="text/csv"
)

st.caption(
    "Returns are simplified and based on the sample data. "
    "They exclude taxes, fees, and the timing of external cash flows."
)


4. Run the dashboard
In the VS Code terminal, make sure you are inside the Day05_Financial_Dashboard folder, then run:
python -m streamlit run app.py
Streamlit should open the dashboard in your browser. If it does not, use the local URL shown in the terminal.
Test these features
1.	Confirm the four metric cards appear.
2.	Select and deselect asset types in the sidebar.
3.	Check that the charts and table respond to the filter.
4.	Download the filtered holdings CSV.
5.	Confirm the dashboard still works when no asset type is selected.
Note: The metric cards intentionally show totals for the entire portfolio, while the charts and table show the filtered holdings. This distinction is useful to explain in an interview.
5. Assignment
Make these changes yourself:
1.	Add one more fictional holding.
2.	Add a dropdown or filter for sector.
3.	Add a bar chart showing profit/loss by holding.
4.	Add a metric showing the number of holdings.
5.	Add a short explanation under the dashboard describing the return calculation and its limitations.
6. Interview practice
Answer these aloud:
1.	What is Streamlit, and why is it useful for data applications?
2.	How does st.columns() help organize a dashboard?
3.	What is the difference between a Streamlit metric and a Plotly chart?
4.	How does a sidebar filter affect the displayed data?
5.	Why should dashboard totals and filtered chart values be clearly distinguished?
6.	How would you let users upload their own CSV file?
7.	What should you consider before showing confidential financial data in a dashboard?
7. Completion checklist
•	The dashboard runs locally.
•	Metric cards display portfolio totals.
•	Asset-type filtering updates charts and table.
•	The CSV download works.
•	I added a holding and a sector filter.
•	I can explain the dashboard’s return calculation and limitations.
When you finish, send “Day 5 completed” or paste any error. Next is Day 6 — Financial APIs and ETL.
