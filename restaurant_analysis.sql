-- Restaurant Sales & Performance Analytics
-- Database: MySQL 8+
-- Import Dataset/restaurant_orders_raw.csv into a table named restaurant_orders.

-- 1. Total completed orders and net revenue
SELECT COUNT(*) AS completed_orders,
       ROUND(SUM(Net_Sales_PKR), 2) AS net_revenue_pkr
FROM restaurant_orders
WHERE Order_Status = 'Completed';

-- 2. Revenue by menu category
SELECT Category,
       COUNT(*) AS order_lines,
       ROUND(SUM(Net_Sales_PKR), 2) AS revenue_pkr
FROM restaurant_orders
WHERE Order_Status = 'Completed'
GROUP BY Category
ORDER BY revenue_pkr DESC;

-- 3. Revenue by payment method
SELECT Payment_Method,
       COUNT(*) AS order_lines,
       ROUND(SUM(Net_Sales_PKR), 2) AS revenue_pkr
FROM restaurant_orders
WHERE Order_Status = 'Completed'
GROUP BY Payment_Method
ORDER BY revenue_pkr DESC;

-- 4. Peak ordering hours
SELECT Order_Hour,
       COUNT(*) AS order_lines
FROM restaurant_orders
WHERE Order_Status = 'Completed'
GROUP BY Order_Hour
ORDER BY order_lines DESC;

-- 5. Branch performance
SELECT Branch,
       COUNT(*) AS order_lines,
       ROUND(SUM(Net_Sales_PKR), 2) AS revenue_pkr
FROM restaurant_orders
WHERE Order_Status = 'Completed'
GROUP BY Branch
ORDER BY revenue_pkr DESC;

-- 6. Monthly sales trend
SELECT DATE_FORMAT(STR_TO_DATE(Order_Date, '%Y-%m-%d'), '%Y-%m') AS sales_month,
       ROUND(SUM(Net_Sales_PKR), 2) AS revenue_pkr
FROM restaurant_orders
WHERE Order_Status = 'Completed'
GROUP BY sales_month
ORDER BY sales_month;

-- 7. Order status mix
SELECT Order_Status, COUNT(*) AS total_orders
FROM restaurant_orders
GROUP BY Order_Status;

-- 8. Average customer rating by branch
SELECT Branch, ROUND(AVG(Customer_Rating), 2) AS avg_rating
FROM restaurant_orders
WHERE Order_Status = 'Completed'
GROUP BY Branch
ORDER BY avg_rating DESC;
