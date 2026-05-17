import pandas as pd
import numpy as np

customers = pd.read_csv('../data/processed/customers_cleaned.csv')
np.random.seed(42)

products = pd.DataFrame({
    'product_id': [1, 2, 3, 4, 5],
    'product_name': [
        'Credit Card',
        'Deposit',
        'Mutual Fund',
        'Loan',
        'Insurance'
    ],
    'product_type': [
        'Card',
        'Savings',
        'Investment',
        'Lending',
        'Insurance'
    ],
    'revenue_proxy': [1500, 3000, 5000, 8000, 2500]
})


# =========================
# 3. Create managers table
# =========================

managers = pd.DataFrame({
    'manager_id': range(1, 21),
    'branch': [
        'Branch A', 'Branch B', 'Branch C', 'Branch D', 'Branch E'
    ] * 4,
    'city': [
        'Moscow',
        'Saint Petersburg',
        'Kazan',
        'Nizhny Novgorod',
        'Samara'
    ] * 4,
    'experience_months': np.random.randint(3, 60, 20)
})


# =========================
# 4. Create sales table
# =========================

n_sales = 5000

sales = pd.DataFrame({
    'sale_id': range(1, n_sales + 1),
    'customer_id': np.random.choice(customers['customer_id'], n_sales),
    'product_id': np.random.choice(products['product_id'], n_sales),
    'manager_id': np.random.choice(managers['manager_id'], n_sales),
    'sale_date': np.random.choice(
        pd.date_range('2024-01-01', '2025-12-31'),
        n_sales
    ),
    'channel': np.random.choice(
        ['Warm Meeting', 'Cold Traffic', 'Phone Call', 'Branch Visit', 'Online'],
        n_sales,
        p=[0.25, 0.25, 0.20, 0.20, 0.10]
    ),
    'status': np.random.choice(
        ['Success', 'Declined', 'Pending'],
        n_sales,
        p=[0.35, 0.55, 0.10]
    ),
    'amount': np.random.randint(1000, 300000, n_sales)
})


# =========================
# 5. Save tables
# =========================

products.to_csv('../data/processed/products.csv', index=False)
managers.to_csv('../data/processed/managers.csv', index=False)
sales.to_csv('../data/processed/sales.csv', index=False)


# =========================
# 6. Check results
# =========================

print('PRODUCTS:')
print(products.head())
print('Shape:', products.shape)

print('\nMANAGERS:')
print(managers.head())
print('Shape:', managers.shape)

print('\nSALES:')
print(sales.head())
print('Shape:', sales.shape)

print('\nSALES STATUS DISTRIBUTION:')
print(sales['status'].value_counts())

print('\nSALES CHANNEL DISTRIBUTION:')
print(sales['channel'].value_counts())

print('\nSaved files:')
print('../data/processed/products.csv')
print('../data/processed/managers.csv')
print('../data/processed/sales.csv')