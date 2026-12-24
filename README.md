# ReadyNest Corp. — Week 1 Data Analytics Project
## Project: Sales Data Analysis & Business Insights

**Dataset:** Tableau Sample Superstore Sales  
**Dataset source:** https://public.tableau.com/app/learn/sample-data  
**Important data note:** Tableau describes Superstore as sample data for a fictitious retail company. It is a published educational dataset, not confidential or verified transactions from a real company. Do not describe it as actual company data.

## Project objective
Explore sales performance by month, product category, and region; check data quality; and build a first dashboard prototype.

## Business questions
1. How do sales change month by month?
2. Which product categories generate the highest sales?
3. Which regions contribute the most sales?
4. Which categories or regions have low or negative profit?
5. Are there missing values or duplicate records that could affect the analysis?

## KPIs
- Total Sales = sum of `Sales`
- Total Profit = sum of `Profit`
- Total Orders = number of unique `Order ID` values
- Total Customers = number of unique `Customer ID` values
- Average Order Value = Total Sales / Total Orders
- Profit Margin = Total Profit / Total Sales × 100

## Folder structure
```text
ReadyNest_Week1_Data_Analytics/
├── README.md
├── PROJECT_PLAN.md
├── DATA_DICTIONARY.csv
├── requirements.txt
├── .gitignore
├── data/
│   └── PUT_TABLEAU_CSV_HERE.txt
├── notebooks/
│   └── week1_sales_analysis.ipynb
├── src/
│   └── first_data_check.py
├── dashboard/
│   └── app.py
└── reports/
    └── LINKEDIN_POST_DRAFT.txt
```

## Setup (Windows)
1. Download the CSV version of **Superstore Sales** from the Tableau sample-data page linked above.
2. Save it in `data/` as `Sample_Superstore.csv`.
3. Install Python 3.10 or later.
4. Open a terminal in this project folder and run:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```
5. Run the first data check:
   ```bash
   python src/first_data_check.py
   ```
6. Start the dashboard:
   ```bash
   streamlit run dashboard/app.py
   ```

## GitHub setup
Create a new **public** repository named `readynest-week1-sales-analytics`. Upload the project files. Do not upload private/personal data. The dataset is optional to upload; if you upload it, check the dataset's terms and repository size. The `.gitignore` excludes the local CSV by default.

## What is not filled in automatically
The actual row count, missing-value counts, duplicate count, summary statistics, and chart findings depend on the CSV downloaded. Run the script/notebook first, then copy the real output into your final report. Never invent these results.
