-- =====================================================
-- 03_sales_analysis.sql
-- Retail Banking Churn & Sales Analytics
-- Purpose: Analyze banking product sales and channel performance
-- =====================================================


-- 1. Sales overview

SELECT
    COUNT(*) AS total_sales_attempts,
    SUM(CASE WHEN status = 'Success' THEN 1 ELSE 0 END) AS successful_sales,
    SUM(CASE WHEN status = 'Declined' THEN 1 ELSE 0 END) AS declined_sales,
    SUM(CASE WHEN status = 'Pending' THEN 1 ELSE 0 END) AS pending_sales,
    ROUND(
        SUM(CASE WHEN status = 'Success' THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
        2
    ) AS conversion_rate_pct
FROM sales;


-- 2. Sales by product

SELECT
    p.product_name,
    p.product_type,
    COUNT(s.sale_id) AS total_attempts,
    SUM(CASE WHEN s.status = 'Success' THEN 1 ELSE 0 END) AS successful_sales,
    ROUND(
        SUM(CASE WHEN s.status = 'Success' THEN 1 ELSE 0 END) * 100.0 / COUNT(s.sale_id),
        2
    ) AS conversion_rate_pct,
    SUM(CASE WHEN s.status = 'Success' THEN s.amount ELSE 0 END) AS total_sales_amount,
    ROUND(
        AVG(CASE WHEN s.status = 'Success' THEN s.amount ELSE NULL END),
        2
    ) AS avg_ticket
FROM sales s
JOIN products p
    ON s.product_id = p.product_id
GROUP BY
    p.product_name,
    p.product_type
ORDER BY total_sales_amount DESC;


-- 3. Sales by channel

SELECT
    channel,
    COUNT(*) AS total_attempts,
    SUM(CASE WHEN status = 'Success' THEN 1 ELSE 0 END) AS successful_sales,
    SUM(CASE WHEN status = 'Declined' THEN 1 ELSE 0 END) AS declined_sales,
    SUM(CASE WHEN status = 'Pending' THEN 1 ELSE 0 END) AS pending_sales,
    ROUND(
        SUM(CASE WHEN status = 'Success' THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
        2
    ) AS conversion_rate_pct,
    SUM(CASE WHEN status = 'Success' THEN amount ELSE 0 END) AS total_sales_amount
FROM sales
GROUP BY channel
ORDER BY conversion_rate_pct DESC;


-- 4. Sales by month

SELECT
    SUBSTR(sale_date, 1, 7) AS sale_month,
    COUNT(*) AS total_attempts,
    SUM(CASE WHEN status = 'Success' THEN 1 ELSE 0 END) AS successful_sales,
    ROUND(
        SUM(CASE WHEN status = 'Success' THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
        2
    ) AS conversion_rate_pct,
    SUM(CASE WHEN status = 'Success' THEN amount ELSE 0 END) AS total_sales_amount
FROM sales
GROUP BY SUBSTR(sale_date, 1, 7)
ORDER BY sale_month;


-- 5. Sales by customer region

SELECT
    c.region,
    COUNT(s.sale_id) AS total_attempts,
    SUM(CASE WHEN s.status = 'Success' THEN 1 ELSE 0 END) AS successful_sales,
    ROUND(
        SUM(CASE WHEN s.status = 'Success' THEN 1 ELSE 0 END) * 100.0 / COUNT(s.sale_id),
        2
    ) AS conversion_rate_pct,
    SUM(CASE WHEN s.status = 'Success' THEN s.amount ELSE 0 END) AS total_sales_amount
FROM sales s
JOIN customers c
    ON s.customer_id = c.customer_id
GROUP BY c.region
ORDER BY total_sales_amount DESC;


-- 6. Sales by branch

SELECT
    m.branch,
    m.city,
    COUNT(s.sale_id) AS total_attempts,
    SUM(CASE WHEN s.status = 'Success' THEN 1 ELSE 0 END) AS successful_sales,
    ROUND(
        SUM(CASE WHEN s.status = 'Success' THEN 1 ELSE 0 END) * 100.0 / COUNT(s.sale_id),
        2
    ) AS conversion_rate_pct,
    SUM(CASE WHEN s.status = 'Success' THEN s.amount ELSE 0 END) AS total_sales_amount
FROM sales s
JOIN managers m
    ON s.manager_id = m.manager_id
GROUP BY
    m.branch,
    m.city
ORDER BY total_sales_amount DESC;