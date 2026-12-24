# Explain your Week 1 project in assessment

## 30-second explanation
"My project is Sales Data Analysis & Business Insights. I used Tableau's Sample Superstore educational dataset. First, I defined the business problem, five questions and KPIs. Then I used Python and Pandas to load the data and inspect its shape, data types, missing values, duplicates and summary statistics. Finally, I prepared a dashboard prototype showing monthly sales, sales by category and sales by region."

## Key terms
- Dataset: an organized collection of data.
- Data cleaning: identifying and correcting data-quality problems.
- EDA: Exploratory Data Analysis; examining data to understand patterns.
- KPI: Key Performance Indicator; a measurable value used to track performance.
- Data dictionary: a document explaining each column.
- Missing value: a blank/unknown value in a field.
- Duplicate: a repeated row or record.
- Dashboard: a visual summary of important metrics and charts.
- Repository: a project folder stored and tracked by Git; GitHub hosts it online.

## Questions you may be asked
**Q1. Why did you choose this dataset?**  
It contains sales, profit, customer, product, date and region fields, so it supports the required Week 1 analysis.

**Q2. What is Pandas?**  
Pandas is a Python library used to load, organize, inspect and analyze tabular data.

**Q3. What does `df.shape` show?**  
It returns the number of rows and columns.

**Q4. What does `df.isna().sum()` do?**  
It counts missing values in each column.

**Q5. What does `df.duplicated().sum()` do?**  
It counts rows that are exact duplicates of earlier rows.

**Q6. Why should you not delete every duplicate automatically?**  
A repeated-looking record may be valid. Inspect it and understand the data before removing it.

**Q7. What is the difference between sales and profit?**  
Sales is the amount earned from selling; profit is the amount remaining after costs.

**Q8. What are the three dashboard charts?**  
Monthly sales trend, sales by category, and sales by region.

## Important honesty check
Run the code on the downloaded dataset and learn the actual outputs. Do not claim a row count, missing-value count, duplicate count, or insight unless you have checked it yourself.
