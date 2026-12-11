CREATE DATABASE retail_analytics;
USE retail_analytics;

CREATE TABLE sales (
    sale_id INT PRIMARY KEY,
    salesperson VARCHAR(50),
    region VARCHAR(50),
    amount DECIMAL(10, 2),
    sale_date DATE
);

CREATE DATABASE retail_analytics;
USE retail_analytics; 
DROP TABLE IF EXISTS sales ;

CREATE TABLE sales (
    sale_id INT PRIMARY KEY,
    salesperson VARCHAR(50),
    region VARCHAR(50),
    amount DECIMAL(10, 2),
    sale_date DATE
);

INSERT INTO sales (sale_id, salesperson, region, amount, sale_date) VALUES
(1, 'Aarav', 'North', 1200.00, '2026-01-10'),
(2, 'Priya', 'North', 2500.00, '2026-01-12'),
(3, 'Rohan', 'South', 1800.00, '2026-01-15'),
(4, 'Sneha', 'South', 3200.00, '2026-01-18'),
(5, 'Vikram', 'East', 900.00, '2026-01-20'),
(6, 'Ananya', 'East', 2100.00, '2026-01-22'),
(7, 'Priya', 'North', 1400.00, '2026-02-05'),
(8, 'Sneha', 'South', 1500.00, '2026-02-10');
SELECT 
    sale_id, 
    salesperson, 
    region, 
    amount
FROM sales
WHERE amount > (
    SELECT AVG(amount) 
    FROM sales
);
SELECT 
    s1.region, 
    s1.salesperson, 
    s1.amount AS top_sale
FROM sales s1
WHERE s1.amount = (
    SELECT MAX(s2.amount)
    FROM sales s2
    WHERE s2.region = s1.region
);
SELECT region, total_sales
FROM (
    SELECT region, SUM(amount) AS total_sales
    FROM sales
    GROUP BY region
) AS regional_summary
WHERE total_sales > 4000;
WITH regional_summary AS (
    SELECT 
        region, 
        SUM(amount) AS total_sales
    FROM sales
    GROUP BY region
)
SELECT 
    region, 
    total_sales
FROM regional_summary
WHERE total_sales > 4000;

WITH salesperson_totals AS (
    SELECT 
        salesperson, 
        region, 
        SUM(amount) AS total_revenue
    FROM sales
    GROUP BY salesperson, region
),
ranked_performers AS (
    SELECT 
        salesperson,
        region,
        total_revenue,
        RANK() OVER (PARTITION BY region ORDER BY total_revenue DESC) AS region_rank
    FROM salesperson_totals
)
SELECT 
    region, 
    salesperson, 
    total_revenue
FROM ranked_performers
WHERE region_rank = 1;