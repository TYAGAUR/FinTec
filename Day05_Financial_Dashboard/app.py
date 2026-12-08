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