CREATE DATABASE retail_analytics;
USE retail_analytics;
CREATE TABLE sales (
    sale_id INT PRIMARY KEY,
    sale_date DATE,
    region VARCHAR(50),
    category VARCHAR(50),
    product_name VARCHAR(100),
    quantity INT,
    unit_price DECIMAL(10, 2),
    total_amount DECIMAL(10, 2)
);
INSERT INTO sales VALUES
(1,  '2026-01-05', 'North', 'Electronics', 'Laptop',       2, 1000.00, 2000.00),
(2,  '2026-01-12', 'North', 'Furniture',   'Desk Chair',   5,  150.00,  750.00),
(3,  '2026-01-18', 'South', 'Electronics', 'Smartphone',   4,  600.00, 2400.00),
(4,  '2026-01-25', 'East',  'Clothing',    'Winter Coat', 10,  120.00, 1200.00),
(5,  '2026-02-03', 'North', 'Electronics', 'Monitor',      3,  300.00,  900.00),
(6,  '2026-02-14', 'South', 'Furniture',   'Standing Desk',2,  500.00, 1000.00),
(7,  '2026-02-19', 'West',  'Clothing',    'Running Shoes',8,   90.00,  720.00),
(8,  '2026-02-27', 'East',  'Electronics', 'Tablet',       6,  400.00, 2400.00),
(9,  '2026-03-04', 'North', 'Clothing',    'Jeans',       12,   60.00,  720.00),
(10, '2026-03-11', 'South', 'Electronics', 'Headphones',  15,  100.00, 1500.00),
(11, '2026-03-20', 'West',  'Furniture',   'Bookshelf',    4,  200.00,  800.00),
(12, '2026-03-28', 'East',  'Furniture',   'Sofa',         1, 1200.00, 1200.00);

SELECT COUNT(*) AS total_transactions 
FROM sales;

SELECT COUNT(DISTINCT region) AS active_regions 
FROM sales;

SELECT SUM(total_amount) AS total_revenue 
FROM sales;

SELECT SUM(quantity) AS total_electronics_units 
FROM sales 
WHERE category = 'Electronics';

SELECT ROUND(AVG(total_amount), 2) AS avg_order_value 
FROM sales;


SELECT ROUND(AVG(unit_price), 2) AS avg_item_price 
FROM sales;

SELECT MAX(total_amount) AS largest_sale 
FROM sales;

SELECT MIN(quantity) AS smallest_order_qty 
FROM sales;
-- Multi-dimensional grouping by Region, Category, and Month
SELECT 
    region,
    category,
    DATE_FORMAT(sale_date, '%Y-%m') AS sale_month,
    COUNT(*) AS order_count,
    SUM(quantity) AS units_sold,
    SUM(total_amount) AS monthly_revenue
FROM sales
GROUP BY 
    region, 
    category, 
    DATE_FORMAT(sale_date, '%Y-%m')
ORDER BY 
    sale_month, 
    region, 
    monthly_revenue DESC;
    
SELECT 
    region,
    category,
    COUNT(*) AS total_orders,
    SUM(total_amount) AS total_revenue,
    ROUND(AVG(total_amount), 2) AS avg_order_value
FROM sales
GROUP BY region, category
HAVING SUM(total_amount) > 2000 
   AND COUNT(*) >= 2
ORDER BY total_revenue DESC;
-- Calculate a chronological running total of revenue AND each region's total revenue
SELECT 
    sale_id,
    sale_date,
    region,
    product_name,
    total_amount,
   
    SUM(total_amount) OVER (ORDER BY sale_date, sale_id) AS running_total_revenue,
    
    SUM(total_amount) OVER (PARTITION BY region) AS region_total_revenue
FROM sales
ORDER BY sale_date, sale_id;