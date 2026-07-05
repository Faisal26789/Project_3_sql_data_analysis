import pandas as pd
import sqlite3

df = pd.read_excel("Online-Store-Orders-Cleaned.xlsx")

conn = sqlite3.connect("orders.db")
df.to_sql("orders", conn, if_exists="replace", index=False)
cur = conn.cursor()

def run(title, query):
    print(f"\n-- {title} --")
    print(query.strip())
    result = pd.read_sql_query(query, conn)
    print(result.to_string(index=False))
    return result

# 1. simple filter
run("Cancelled orders", """
SELECT OrderID, Product, TotalPrice
FROM orders
WHERE OrderStatus = 'Cancelled'
LIMIT 5;
""")

# 2. sorting
run("Top 10 highest value orders", """
SELECT OrderID, Product, TotalPrice
FROM orders
ORDER BY TotalPrice DESC
LIMIT 10;
""")

# 3. count per group
run("Number of orders per product", """
SELECT Product, COUNT(*) AS order_count
FROM orders
GROUP BY Product
ORDER BY order_count DESC;
""")

# 4. sum per group
run("Total revenue per product", """
SELECT Product, SUM(TotalPrice) AS revenue
FROM orders
GROUP BY Product
ORDER BY revenue DESC;
""")

# 5. average per group
run("Average order value per payment method", """
SELECT PaymentMethod, AVG(TotalPrice) AS avg_order_value
FROM orders
GROUP BY PaymentMethod
ORDER BY avg_order_value DESC;
""")

# 6. filter + group
run("Revenue by referral source (delivered orders only)", """
SELECT ReferralSource, SUM(TotalPrice) AS revenue
FROM orders
WHERE OrderStatus = 'Delivered'
GROUP BY ReferralSource
ORDER BY revenue DESC;
""")

# 7. count + group
run("Order status distribution", """
SELECT OrderStatus, COUNT(*) AS total
FROM orders
GROUP BY OrderStatus
ORDER BY total DESC;
""")

# 8. multiple aggregations together
run("Orders, revenue and avg value per product", """
SELECT Product,
       COUNT(*) AS orders,
       SUM(TotalPrice) AS revenue,
       ROUND(AVG(TotalPrice), 2) AS avg_value
FROM orders
GROUP BY Product
ORDER BY revenue DESC;
""")

# 9. group by month
run("Monthly revenue trend", """
SELECT strftime('%Y-%m', Date) AS month, SUM(TotalPrice) AS revenue
FROM orders
GROUP BY month
ORDER BY month;
""")

# 10. group + having (top customers)
run("Top 10 customers by total spend", """
SELECT CustomerID,
       COUNT(*) AS orders,
       SUM(TotalPrice) AS total_spent
FROM orders
GROUP BY CustomerID
HAVING orders > 1
ORDER BY total_spent DESC
LIMIT 10;
""")

conn.close()
print("\ndone - orders.db created")
