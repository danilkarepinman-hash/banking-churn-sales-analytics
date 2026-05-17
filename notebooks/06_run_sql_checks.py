import sqlite3
import pandas as pd

db_path = '../data/processed/banking_analytics.db'

conn = sqlite3.connect(db_path)

queries = {
    'row_counts': """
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
    """,

    'missing_customer_links': """
        SELECT
            COUNT(*) AS missing_customer_links
        FROM sales s
        LEFT JOIN customers c
            ON s.customer_id = c.customer_id
        WHERE c.customer_id IS NULL;
    """,

    'missing_product_links': """
        SELECT
            COUNT(*) AS missing_product_links
        FROM sales s
        LEFT JOIN products p
            ON s.product_id = p.product_id
        WHERE p.product_id IS NULL;
    """,

    'missing_manager_links': """
        SELECT
            COUNT(*) AS missing_manager_links
        FROM sales s
        LEFT JOIN managers m
            ON s.manager_id = m.manager_id
        WHERE m.manager_id IS NULL;
    """
}

for query_name, query in queries.items():
    print(f'\n{query_name.upper()}')
    result = pd.read_sql_query(query, conn)
    print(result)

conn.close()