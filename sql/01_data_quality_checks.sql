-- =====================================================
-- 01_data_quality_checks.sql
-- Retail Banking Churn & Sales Analytics
-- Purpose: Basic data quality checks for all tables
-- =====================================================


-- 1. Row counts for all main tables

SELECT 'customers' AS table_name, COUNT(*) AS row_count
FROM customers

UNION ALL

SELECT 'products' AS table_name, COUNT(*) AS row_count
FROM products

UNION ALL

SELECT 'managers' AS table_name, COUNT(*) AS row_count
FROM managers

UNION ALL

SELECT 'sales' AS table_name, COUNT(*) AS row_count
FROM sales;


-- 2. Check duplicate customer IDs

SELECT
    customer_id,
    COUNT(*) AS duplicate_count
FROM customers
GROUP BY customer_id
HAVING COUNT(*) > 1;


-- 3. Check duplicate product IDs

SELECT
    product_id,
    COUNT(*) AS duplicate_count
FROM products
GROUP BY product_id
HAVING COUNT(*) > 1;


-- 4. Check duplicate manager IDs

SELECT
    manager_id,
    COUNT(*) AS duplicate_count
FROM managers
GROUP BY manager_id
HAVING COUNT(*) > 1;


-- 5. Check duplicate sale IDs

SELECT
    sale_id,
    COUNT(*) AS duplicate_count
FROM sales
GROUP BY sale_id
HAVING COUNT(*) > 1;


-- 6. Check missing values in customers

SELECT
    SUM(CASE WHEN customer_id IS NULL THEN 1 ELSE 0 END) AS missing_customer_id,
    SUM(CASE WHEN credit_score IS NULL THEN 1 ELSE 0 END) AS missing_credit_score,
    SUM(CASE WHEN region IS NULL THEN 1 ELSE 0 END) AS missing_region,
    SUM(CASE WHEN gender IS NULL THEN 1 ELSE 0 END) AS missing_gender,
    SUM(CASE WHEN age IS NULL THEN 1 ELSE 0 END) AS missing_age,
    SUM(CASE WHEN balance IS NULL THEN 1 ELSE 0 END) AS missing_balance,
    SUM(CASE WHEN churn_flag IS NULL THEN 1 ELSE 0 END) AS missing_churn_flag
FROM customers;


-- 7. Check missing values in sales

SELECT
    SUM(CASE WHEN sale_id IS NULL THEN 1 ELSE 0 END) AS missing_sale_id,
    SUM(CASE WHEN customer_id IS NULL THEN 1 ELSE 0 END) AS missing_customer_id,
    SUM(CASE WHEN product_id IS NULL THEN 1 ELSE 0 END) AS missing_product_id,
    SUM(CASE WHEN manager_id IS NULL THEN 1 ELSE 0 END) AS missing_manager_id,
    SUM(CASE WHEN sale_date IS NULL THEN 1 ELSE 0 END) AS missing_sale_date,
    SUM(CASE WHEN channel IS NULL THEN 1 ELSE 0 END) AS missing_channel,
    SUM(CASE WHEN status IS NULL THEN 1 ELSE 0 END) AS missing_status,
    SUM(CASE WHEN amount IS NULL THEN 1 ELSE 0 END) AS missing_amount
FROM sales;


-- 8. Check sales rows without matching customers

SELECT
    s.sale_id,
    s.customer_id
FROM sales s
LEFT JOIN customers c
    ON s.customer_id = c.customer_id
WHERE c.customer_id IS NULL;


-- 9. Check sales rows without matching products

SELECT
    s.sale_id,
    s.product_id
FROM sales s
LEFT JOIN products p
    ON s.product_id = p.product_id
WHERE p.product_id IS NULL;


-- 10. Check sales rows without matching managers

SELECT
    s.sale_id,
    s.manager_id
FROM sales s
LEFT JOIN managers m
    ON s.manager_id = m.manager_id
WHERE m.manager_id IS NULL;