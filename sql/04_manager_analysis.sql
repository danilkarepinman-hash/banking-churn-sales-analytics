-- =====================================================
-- 04_manager_analysis.sql
-- Retail Banking Churn & Sales Analytics
-- Purpose: Analyze manager, branch and city performance
-- =====================================================


-- 1. Manager performance ranking by total sales amount

SELECT
    m.manager_id,
    m.branch,
    m.city,
    m.experience_months,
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
JOIN managers m
    ON s.manager_id = m.manager_id
GROUP BY
    m.manager_id,
    m.branch,
    m.city,
    m.experience_months
ORDER BY total_sales_amount DESC;


-- 2. Top 5 managers by successful sales count

SELECT
    m.manager_id,
    m.branch,
    m.city,
    COUNT(s.sale_id) AS total_attempts,
    SUM(CASE WHEN s.status = 'Success' THEN 1 ELSE 0 END) AS successful_sales
FROM sales s
JOIN managers m
    ON s.manager_id = m.manager_id
GROUP BY
    m.manager_id,
    m.branch,
    m.city
ORDER BY successful_sales DESC
LIMIT 5;


-- 3. Top 5 managers by conversion rate

SELECT
    m.manager_id,
    m.branch,
    m.city,
    COUNT(s.sale_id) AS total_attempts,
    SUM(CASE WHEN s.status = 'Success' THEN 1 ELSE 0 END) AS successful_sales,
    ROUND(
        SUM(CASE WHEN s.status = 'Success' THEN 1 ELSE 0 END) * 100.0 / COUNT(s.sale_id),
        2
    ) AS conversion_rate_pct
FROM sales s
JOIN managers m
    ON s.manager_id = m.manager_id
GROUP BY
    m.manager_id,
    m.branch,
    m.city
ORDER BY conversion_rate_pct DESC
LIMIT 5;


-- 4. Branch performance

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


-- 5. City performance

SELECT
    m.city,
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
JOIN managers m
    ON s.manager_id = m.manager_id
GROUP BY m.city
ORDER BY total_sales_amount DESC;


-- 6. Manager performance with ranking

WITH manager_performance AS (
    SELECT
        m.manager_id,
        m.branch,
        m.city,
        COUNT(s.sale_id) AS total_attempts,
        SUM(CASE WHEN s.status = 'Success' THEN 1 ELSE 0 END) AS successful_sales,
        SUM(CASE WHEN s.status = 'Success' THEN s.amount ELSE 0 END) AS total_sales_amount
    FROM sales s
    JOIN managers m
        ON s.manager_id = m.manager_id
    GROUP BY
        m.manager_id,
        m.branch,
        m.city
)

SELECT
    manager_id,
    branch,
    city,
    total_attempts,
    successful_sales,
    total_sales_amount,
    RANK() OVER (ORDER BY total_sales_amount DESC) AS sales_amount_rank,
    RANK() OVER (ORDER BY successful_sales DESC) AS successful_sales_rank
FROM manager_performance
ORDER BY sales_amount_rank;