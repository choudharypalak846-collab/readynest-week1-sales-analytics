from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title="InsightIQ — Sales Overview", layout="wide")
st.title("InsightIQ | Sales Analytics Dashboard")
st.caption("Week 1 prototype — Tableau Sample Superstore educational dataset")

data_path = Path(__file__).resolve().parents[1] / "data" / "Sample_Superstore.csv"
if not data_path.exists():
    st.error("Dataset not found. Save the downloaded CSV as data/Sample_Superstore.csv.")
    st.stop()

df = pd.read_csv(data_path)
required = ["Sales", "Profit", "Order ID", "Customer ID", "Order Date", "Category", "Region"]
missing = [c for c in required if c not in df.columns]
if missing:
    st.error(f"Expected columns are missing: {missing}. Check that you downloaded the Tableau Superstore Orders data.")
    st.stop()

df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
orders = df["Order ID"].nunique()
customers = df["Customer ID"].nunique()
aov = total_sales / orders if orders else 0

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Sales", f"${total_sales:,.0f}")
c2.metric("Total Profit", f"${total_profit:,.0f}")
c3.metric("Orders", f"{orders:,}")
c4.metric("Customers", f"{customers:,}")

st.subheader("Monthly sales trend")
monthly = (df.dropna(subset=["Order Date"])
             .assign(Month=lambda x: x["Order Date"].dt.to_period("M").astype(str))
             .groupby("Month", as_index=True)["Sales"].sum())
st.line_chart(monthly)

left, right = st.columns(2)
with left:
    st.subheader("Sales by category")
    st.bar_chart(df.groupby("Category")["Sales"].sum().sort_values(ascending=False))
with right:
    st.subheader("Sales by region")
    st.bar_chart(df.groupby("Region")["Sales"].sum().sort_values(ascending=False))

st.subheader("Profit by category")
st.bar_chart(df.groupby("Category")["Profit"].sum())

st.caption(f"Average order value: ${aov:,.2f}. Values are calculated from the loaded CSV.")
