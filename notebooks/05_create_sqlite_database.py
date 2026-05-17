import pandas as pd
import sqlite3
import os

customers = pd.read_csv('../data/processed/customers_cleaned.csv')
products = pd.read_csv('../data/processed/products.csv')
managers = pd.read_csv('../data/processed/managers.csv')
sales = pd.read_csv('../data/processed/sales.csv')

db_path = '../data/processed/banking_analytics.db'

if os.path.exists(db_path):
    os.remove(db_path)

conn = sqlite3.connect(db_path)

customers.to_sql('customers', conn, index=False, if_exists='replace')
products.to_sql('products', conn, index=False, if_exists='replace')
managers.to_sql('managers', conn, index=False, if_exists='replace')
sales.to_sql('sales', conn, index=False, if_exists='replace')

tables_query = """
SELECT name
FROM sqlite_master
WHERE type = 'table';
"""

tables = pd.read_sql_query(tables_query, conn)

print('TABLES IN DATABASE:')
print(tables)

print('\nROW COUNTS:')

for table_name in ['customers', 'products', 'managers', 'sales']:
    query = f"SELECT COUNT(*) AS row_count FROM {table_name};"
    result = pd.read_sql_query(query, conn)
    print(f'{table_name}:', result.loc[0, 'row_count'])

test_query = """
SELECT
    s.sale_id,
    s.customer_id,
    c.region,
    c.age_group,
    p.product_name,
    m.branch,
    s.channel,
    s.status,
    s.amount
FROM sales s
LEFT JOIN customers c ON s.customer_id = c.customer_id
LEFT JOIN products p ON s.product_id = p.product_id
LEFT JOIN managers m ON s.manager_id = m.manager_id
LIMIT 10;
"""

test_result = pd.read_sql_query(test_query, conn)

print('\nTEST JOIN RESULT:')
print(test_result)

conn.close()

print('\nSQLite database created successfully:')
print(db_path)