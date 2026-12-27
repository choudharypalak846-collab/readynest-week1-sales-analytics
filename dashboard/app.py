
from pathlib import Path
from io import BytesIO

import pandas as pd
import streamlit as st

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

st.set_page_config(
    page_title="InsightIQ - Sales Analytics",
    layout="wide"
)

st.title("InsightIQ | Sales Analytics Dashboard")
st.caption("Week 1 Project - Interactive Sales Analytics")

# ---------------- DATA UPLOAD ----------------

st.sidebar.header("Upload Dataset")

uploaded_file = st.sidebar.file_uploader(
    "Upload CSV or Excel file",
    type=["csv", "xlsx"]
)

if uploaded_file is not None:
    try:
        if uploaded_file.name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)
    except Exception as e:
        st.error(f"Unable to read file: {e}")
        st.stop()
else:
    data_path = (
        Path(__file__).resolve().parents[1]
        / "data"
        / "Sample_Superstore.csv"
    )

    if not data_path.exists():
        st.error("Dataset not found. Please upload a CSV or Excel file.")
        st.stop()

    df = pd.read_csv(data_path)

# ---------------- VALIDATION ----------------

required = [
    "Sales",
    "Profit",
    "Order ID",
    "Customer ID",
    "Order Date",
    "Category",
    "Region"
]

missing = [col for col in required if col not in df.columns]

if missing:
    st.error(f"Missing required columns: {missing}")
    st.stop()

df["Order Date"] = pd.to_datetime(
    df["Order Date"], errors="coerce"
)

df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")
df["Profit"] = pd.to_numeric(df["Profit"], errors="coerce")

df = df.dropna(subset=["Sales", "Profit"])

# ---------------- FILTERS ----------------

st.sidebar.header("Dashboard Filters")

categories = st.sidebar.multiselect(
    "Select Category",
    options=sorted(df["Category"].dropna().unique()),
    default=sorted(df["Category"].dropna().unique())
)

regions = st.sidebar.multiselect(
    "Select Region",
    options=sorted(df["Region"].dropna().unique()),
    default=sorted(df["Region"].dropna().unique())
)

filtered_df = df[
    df["Category"].isin(categories)
    & df["Region"].isin(regions)
]

if filtered_df.empty:
    st.warning("No data available for selected filters.")
    st.stop()

# ---------------- KPIs ----------------

total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
orders = filtered_df["Order ID"].nunique()
customers = filtered_df["Customer ID"].nunique()

aov = total_sales / orders if orders else 0

st.subheader("Business Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Sales", f"${total_sales:,.2f}")
c2.metric("Total Profit", f"${total_profit:,.2f}")
c3.metric("Total Orders", f"{orders:,}")
c4.metric("Total Customers", f"{customers:,}")

st.caption(f"Average Order Value: ${aov:,.2f}")

# ---------------- SALES TREND ----------------

st.subheader("Monthly Sales Trend")

monthly = (
    filtered_df.dropna(subset=["Order Date"])
    .assign(
        Month=lambda x: x["Order Date"]
        .dt.to_period("M").astype(str)
    )
    .groupby("Month")["Sales"]
    .sum()
)

st.line_chart(monthly)

# ---------------- CATEGORY AND REGION ----------------

left, right = st.columns(2)

with left:
    st.subheader("Sales by Category")
    category_sales = (
        filtered_df.groupby("Category")["Sales"]
        .sum().sort_values(ascending=False)
    )
    st.bar_chart(category_sales)

with right:
    st.subheader("Sales by Region")
    region_sales = (
        filtered_df.groupby("Region")["Sales"]
        .sum().sort_values(ascending=False)
    )
    st.bar_chart(region_sales)

# ---------------- PROFIT ----------------

st.subheader("Profit by Category")

category_profit = (
    filtered_df.groupby("Category")["Profit"]
    .sum().sort_values(ascending=False)
)

st.bar_chart(category_profit)

# ---------------- BUSINESS INSIGHTS ----------------

st.subheader("Business Insights")

top_category = category_sales.idxmax()
best_region = (
    filtered_df.groupby("Region")["Profit"]
    .sum().idxmax()
)

best_region_profit = filtered_df.groupby("Region")[
    "Profit"
].sum().max()

col1, col2 = st.columns(2)

col1.info(
    f"Top Sales Category: {top_category} "
    f"(${category_sales.max():,.2f})"
)

col2.success(
    f"Most Profitable Region: {best_region} "
    f"(${best_region_profit:,.2f})"
)

if total_profit >= 0:
    st.success("Business Performance: Overall Profit")
else:
    st.warning("Business Performance: Overall Loss")

# ---------------- DATA PREVIEW ----------------

st.subheader("Dataset Preview")

st.write(
    f"Rows: {len(filtered_df):,} | "
    f"Columns: {len(filtered_df.columns)}"
)

st.dataframe(filtered_df.head(100), use_container_width=True)

# ---------------- CSV DOWNLOAD ----------------

st.subheader("Download Reports")

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download CSV Report",
    data=csv_data,
    file_name="InsightIQ_Sales_Report.csv",
    mime="text/csv"
)

# ---------------- PDF REPORT ----------------

def generate_pdf():

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=letter
    )

    styles = getSampleStyleSheet()
    elements = []

    elements.append(
        Paragraph(
            "InsightIQ - Sales Analytics Report",
            styles["Title"]
        )
    )

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph("Business Overview", styles["Heading2"])
    )

    kpi_data = [
        ["Metric", "Value"],
        ["Total Sales", f"${total_sales:,.2f}"],
        ["Total Profit", f"${total_profit:,.2f}"],
        ["Total Orders", str(orders)],
        ["Total Customers", str(customers)],
        ["Average Order Value", f"${aov:,.2f}"]
    ]

    table = Table(kpi_data)

    table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 1, colors.grey),
            ("PADDING", (0, 0), (-1, -1), 8)
        ])
    )

    elements.append(table)
    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph("Business Insights", styles["Heading2"])
    )

    elements.append(
        Paragraph(
            f"Top Sales Category: {top_category}",
            styles["Normal"]
        )
    )

    elements.append(
        Paragraph(
            f"Most Profitable Region: {best_region}",
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph("Sales by Category", styles["Heading2"])
    )

    sales_data = [["Category", "Sales"]]

    for category, value in category_sales.items():
        sales_data.append([
            str(category),
            f"${value:,.2f}"
        ])

    sales_table = Table(sales_data)

    sales_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 1, colors.grey),
            ("PADDING", (0, 0), (-1, -1), 8)
        ])
    )

    elements.append(sales_table)

    document.build(elements)

    buffer.seek(0)

    return buffer.getvalue()


pdf_data = generate_pdf()

st.download_button(
    label="Download PDF Report",
    data=pdf_data,
    file_name="InsightIQ_Sales_Report.pdf",
    mime="application/pdf"
)

st.caption("InsightIQ | Sales Analytics Dashboard")
