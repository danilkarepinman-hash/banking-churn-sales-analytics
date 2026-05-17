import pandas as pd

# =========================
# 1. Load raw data
# =========================

customers = pd.read_csv('../data/raw/customers_raw.csv')

print("RAW DATA SHAPE:")
print(customers.shape)

print("\nRAW COLUMNS:")
print(customers.columns)


# =========================
# 2. Rename columns
# =========================

customers = customers.rename(columns={
    'CustomerId': 'customer_id',
    'CreditScore': 'credit_score',
    'Geography': 'region',
    'Gender': 'gender',
    'Age': 'age',
    'Tenure': 'tenure',
    'Balance': 'balance',
    'NumOfProducts': 'num_of_products',
    'HasCrCard': 'has_cr_card',
    'IsActiveMember': 'is_active_member',
    'EstimatedSalary': 'estimated_salary',
    'Exited': 'churn_flag'
})


# =========================
# 3. Drop unnecessary columns
# =========================

customers = customers.drop(columns=['RowNumber', 'Surname'])


# =========================
# 4. Basic text cleaning
# =========================

customers['region'] = customers['region'].str.strip().str.title()
customers['gender'] = customers['gender'].str.strip().str.title()


# =========================
# 5. Create customer segments
# =========================

customers['age_group'] = pd.cut(
    customers['age'],
    bins=[17, 25, 35, 45, 60, 100],
    labels=['18-25', '26-35', '36-45', '46-60', '60+']
)

customers['balance_segment'] = pd.cut(
    customers['balance'],
    bins=[-1, 0, 50000, 100000, 200000, float('inf')],
    labels=['Zero Balance', 'Low Balance', 'Medium Balance', 'High Balance', 'Premium Balance']
)

customers['salary_segment'] = pd.cut(
    customers['estimated_salary'],
    bins=[0, 50000, 100000, 150000, 200000],
    labels=['Low Salary', 'Medium Salary', 'High Salary', 'Premium Salary']
)

customers['credit_score_segment'] = pd.cut(
    customers['credit_score'],
    bins=[300, 579, 669, 739, 799, 900],
    labels=['Poor', 'Fair', 'Good', 'Very Good', 'Excellent']
)


# =========================
# 6. Create readable status columns
# =========================

customers['activity_status'] = customers['is_active_member'].map({
    1: 'Active',
    0: 'Inactive'
})

customers['card_status'] = customers['has_cr_card'].map({
    1: 'Has Credit Card',
    0: 'No Credit Card'
})

customers['churn_status'] = customers['churn_flag'].map({
    1: 'Churned',
    0: 'Stayed'
})


# =========================
# 7. Final data quality check
# =========================

print("\nCLEANED DATA SHAPE:")
print(customers.shape)

print("\nCLEANED COLUMNS:")
print(customers.columns)

print("\nMISSING VALUES:")
print(customers.isna().sum())

print("\nDUPLICATES:")
print(customers.duplicated().sum())

print("\nAGE GROUP DISTRIBUTION:")
print(customers['age_group'].value_counts())

print("\nBALANCE SEGMENT DISTRIBUTION:")
print(customers['balance_segment'].value_counts())

print("\nCHURN DISTRIBUTION:")
print(customers['churn_status'].value_counts())


# =========================
# 8. Save cleaned data
# =========================

customers.to_csv('../data/processed/customers_cleaned.csv', index=False)

print("\nSaved file: ../data/processed/customers_cleaned.csv")