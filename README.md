ni# Project 3: SQL Data Analysis 🗄️

## Overview
This project uses SQL to extract business insights from the cleaned **Online Store Orders** dataset (1,200 orders, from Project 1), covering filtering, sorting, grouping, and aggregation.

## Goal
Use SQL queries to extract insights from a dataset.

## Dataset
`Online-Store-Orders-Cleaned.xlsx` — output of Project 1, loaded into a local SQLite database (`orders.db`) for querying.

## Tools Used
- Python 3
- pandas
- sqlite3

## How It Works
`sql_analysis.py` loads the cleaned Excel file into a SQLite table called `orders`, then runs each query in `queries.sql` and prints the results. SQLite was used instead of a full database server since it needs no setup and is beginner-friendly, while using real, standard SQL syntax.

## Queries & Insights

### 1. Filter with WHERE — Cancelled orders
```sql
SELECT OrderID, Product, TotalPrice FROM orders WHERE OrderStatus = 'Cancelled' LIMIT 5;
```
Pulls out only cancelled orders — the basic building block for any filtered report.

### 2. Sort with ORDER BY — Highest value orders
```sql
SELECT OrderID, Product, TotalPrice FROM orders ORDER BY TotalPrice DESC LIMIT 10;
```
The top order is a Tablet at **$3,456.40**. All top 10 orders are above $3,300.

### 3. GROUP BY + COUNT — Orders per product
Printer leads with **181 orders**, Phone has the fewest at **156**. Order counts are fairly balanced across all 7 products (156–181).

### 4. GROUP BY + SUM — Revenue per product
Chair ($195,620) and Printer ($195,613) generate the most total revenue, Phone the least ($151,722).

### 5. GROUP BY + AVG — Average order value by payment method
Credit Card has the highest average order value (**$1,127.55**), Debit Card the lowest (**$1,001.56**) — a gap of about $126 per order.

### 6. WHERE + GROUP BY — Revenue by referral source (delivered orders only)
Among successfully delivered orders, **Email** drives the most revenue ($64,554), ahead of Facebook and Instagram.

### 7. GROUP BY + COUNT — Order status distribution
Orders are spread almost evenly across 5 statuses. Cancelled (250) and Returned (247) are the two largest groups.

### 8. Multiple aggregations together
Combining COUNT, SUM, and AVG in one query shows Laptop has the highest average order value ($1,110.56) despite not having the top order count or revenue.

### 9. GROUP BY on date — Monthly revenue trend
Revenue swings between roughly $28K and $68K per month from Jan 2023 to Jun 2025, with no clear seasonal pattern.

### 10. GROUP BY + HAVING — Top repeat customers
Only a handful of customers placed more than one order. The top repeat customer (`C38840`) spent **$5,723.23** across 2 orders — noticeably higher than everyone else.

## Key Findings
- Revenue and order counts are fairly evenly spread across products — no single product dominates.
- Credit Card users spend more per order on average than any other payment method.
- Delivered orders are most often driven by email referrals.
- Very few customers are repeat buyers, and one customer stands out as a clear high-value outlier.

## Files in this Repository
- `Online-Store-Orders-Cleaned.xlsx` — input dataset (from Project 1)
- `queries.sql` — all 10 SQL queries used in this analysis
- `sql_analysis.py` — Python script that loads the data into SQLite and runs the queries
- `orders.db` — the resulting SQLite database
- `README.md` — this report

## How to Run
```bash
pip install pandas openpyxl
python sql_analysis.py
```

## Author
Md. Faisal Siddiqui — Data Analytics Intern Project 3
