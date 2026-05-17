-- =====================================================
-- 02_churn_analysis.sql
-- Retail Banking Churn & Sales Analytics
-- Purpose: Analyze customer churn by key customer segments
-- =====================================================


-- 1. Overall churn rate

SELECT
    COUNT(*) AS total_customers,
    SUM(churn_flag) AS churned_customers,
    ROUND(AVG(churn_flag) * 100, 2) AS churn_rate_pct
FROM customers;


-- 2. Churn by age group

SELECT
    age_group,
    COUNT(*) AS total_customers,
    SUM(churn_flag) AS churned_customers,
    ROUND(AVG(churn_flag) * 100, 2) AS churn_rate_pct
FROM customers
GROUP BY age_group
ORDER BY churn_rate_pct DESC;


-- 3. Churn by region

SELECT
    region,
    COUNT(*) AS total_customers,
    SUM(churn_flag) AS churned_customers,
    ROUND(AVG(churn_flag) * 100, 2) AS churn_rate_pct
FROM customers
GROUP BY region
ORDER BY churn_rate_pct DESC;


-- 4. Churn by balance segment

SELECT
    balance_segment,
    COUNT(*) AS total_customers,
    SUM(churn_flag) AS churned_customers,
    ROUND(AVG(churn_flag) * 100, 2) AS churn_rate_pct
FROM customers
GROUP BY balance_segment
ORDER BY churn_rate_pct DESC;


-- 5. Churn by activity status

SELECT
    activity_status,
    COUNT(*) AS total_customers,
    SUM(churn_flag) AS churned_customers,
    ROUND(AVG(churn_flag) * 100, 2) AS churn_rate_pct
FROM customers
GROUP BY activity_status
ORDER BY churn_rate_pct DESC;


-- 6. Churn by number of products

SELECT
    num_of_products,
    COUNT(*) AS total_customers,
    SUM(churn_flag) AS churned_customers,
    ROUND(AVG(churn_flag) * 100, 2) AS churn_rate_pct
FROM customers
GROUP BY num_of_products
ORDER BY num_of_products;


-- 7. Churn by credit score segment

SELECT
    credit_score_segment,
    COUNT(*) AS total_customers,
    SUM(churn_flag) AS churned_customers,
    ROUND(AVG(churn_flag) * 100, 2) AS churn_rate_pct
FROM customers
GROUP BY credit_score_segment
ORDER BY churn_rate_pct DESC;