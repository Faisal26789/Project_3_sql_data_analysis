-- Project 3: SQL Data Analysis
-- Table: orders (loaded from Online-Store-Orders-Cleaned.xlsx)

-- 1. Filter rows with WHERE
SELECT OrderID, Product, TotalPrice
FROM orders
WHERE OrderStatus = 'Cancelled'
LIMIT 5;

-- 2. Sort rows with ORDER BY
SELECT OrderID, Product, TotalPrice
FROM orders
ORDER BY TotalPrice DESC
LIMIT 10;

-- 3. Count orders per product
SELECT Product, COUNT(*) AS order_count
FROM orders
GROUP BY Product
ORDER BY order_count DESC;

-- 4. Total revenue per product
SELECT Product, SUM(TotalPrice) AS revenue
FROM orders
GROUP BY Product
ORDER BY revenue DESC;

-- 5. Average order value per payment method
SELECT PaymentMethod, AVG(TotalPrice) AS avg_order_value
FROM orders
GROUP BY PaymentMethod
ORDER BY avg_order_value DESC;

-- 6. WHERE + GROUP BY combined
SELECT ReferralSource, SUM(TotalPrice) AS revenue
FROM orders
WHERE OrderStatus = 'Delivered'
GROUP BY ReferralSource
ORDER BY revenue DESC;

-- 7. Order status distribution
SELECT OrderStatus, COUNT(*) AS total
FROM orders
GROUP BY OrderStatus
ORDER BY total DESC;

-- 8. Multiple aggregations together
SELECT Product,
       COUNT(*) AS orders,
       SUM(TotalPrice) AS revenue,
       ROUND(AVG(TotalPrice), 2) AS avg_value
FROM orders
GROUP BY Product
ORDER BY revenue DESC;

-- 9. Monthly revenue trend
SELECT strftime('%Y-%m', Date) AS month, SUM(TotalPrice) AS revenue
FROM orders
GROUP BY month
ORDER BY month;

-- 10. Top 10 customers by total spend (repeat customers only)
SELECT CustomerID,
       COUNT(*) AS orders,
       SUM(TotalPrice) AS total_spent
FROM orders
GROUP BY CustomerID
HAVING orders > 1
ORDER BY total_spent DESC
LIMIT 10;
