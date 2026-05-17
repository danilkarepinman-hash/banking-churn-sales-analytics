import pandas as pd

# =========================
# 1. Load processed tables
# =========================

customers = pd.read_csv('../data/processed/customers_cleaned.csv')
products = pd.read_csv('../data/processed/products.csv')
managers = pd.read_csv('../data/processed/managers.csv')
sales = pd.read_csv('../data/processed/sales.csv')


# =========================
# 2. Print shapes
# =========================

print('TABLE SHAPES:')
print('customers:', customers.shape)
print('products:', products.shape)
print('managers:', managers.shape)
print('sales:', sales.shape)


# =========================
# 3. Check missing values
# =========================

print('\nMISSING VALUES:')
print('\nCustomers:')
print(customers.isna().sum())

print('\nProducts:')
print(products.isna().sum())

print('\nManagers:')
print(managers.isna().sum())

print('\nSales:')
print(sales.isna().sum())


# =========================
# 4. Check duplicates
# =========================

print('\nDUPLICATES:')
print('customers duplicates:', customers.duplicated().sum())
print('products duplicates:', products.duplicated().sum())
print('managers duplicates:', managers.duplicated().sum())
print('sales duplicates:', sales.duplicated().sum())


# =========================
# 5. Check primary keys
# =========================

print('\nPRIMARY KEY CHECKS:')
print('Unique customers:', customers['customer_id'].nunique())
print('Total customers:', len(customers))

print('Unique products:', products['product_id'].nunique())
print('Total products:', len(products))

print('Unique managers:', managers['manager_id'].nunique())
print('Total managers:', len(managers))

print('Unique sales:', sales['sale_id'].nunique())
print('Total sales:', len(sales))


# =========================
# 6. Check foreign keys
# =========================

missing_customers = sales[~sales['customer_id'].isin(customers['customer_id'])]
missing_products = sales[~sales['product_id'].isin(products['product_id'])]
missing_managers = sales[~sales['manager_id'].isin(managers['manager_id'])]

print('\nFOREIGN KEY CHECKS:')
print('Sales rows with missing customer_id:', len(missing_customers))
print('Sales rows with missing product_id:', len(missing_products))
print('Sales rows with missing manager_id:', len(missing_managers))


# =========================
# 7. Basic sales distributions
# =========================

print('\nSALES STATUS DISTRIBUTION:')
print(sales['status'].value_counts())

print('\nSALES CHANNEL DISTRIBUTION:')
print(sales['channel'].value_counts())

print('\nSALES DATE RANGE:')
print('Min date:', sales['sale_date'].min())
print('Max date:', sales['sale_date'].max())


# =========================
# 8. Final validation result
# =========================

if (
    len(missing_customers) == 0
    and len(missing_products) == 0
    and len(missing_managers) == 0
):
    print('\nVALIDATION RESULT: All table relationships are correct.')
else:
    print('\nVALIDATION RESULT: There are relationship issues.')