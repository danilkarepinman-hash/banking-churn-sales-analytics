import pandas as pd
import os

# =========================
# 1. Load tables
# =========================

customers = pd.read_csv('../data/processed/customers_cleaned.csv')
products = pd.read_csv('../data/processed/products.csv')
managers = pd.read_csv('../data/processed/managers.csv')
sales = pd.read_csv('../data/processed/sales.csv')

sales['sale_date'] = pd.to_datetime(sales['sale_date'])

os.makedirs('../reports/eda_outputs', exist_ok=True)


# =========================
# 2. Overall churn metrics
# =========================

total_customers = len(customers)
churned_customers = customers['churn_flag'].sum()
churn_rate = customers['churn_flag'].mean() * 100

print('OVERALL CHURN METRICS:')
print('Total customers:', total_customers)
print('Churned customers:', churned_customers)
print('Churn rate:', round(churn_rate, 2), '%')


# =========================
# 3. Churn analysis function
# =========================

def churn_by_segment(df, column_name):
    result = (
        df.groupby(column_name, observed=True)
        .agg(
            total_customers=('customer_id', 'count'),
            churned_customers=('churn_flag', 'sum'),
            churn_rate=('churn_flag', 'mean')
        )
        .reset_index()
    )

    result['churn_rate'] = (result['churn_rate'] * 100).round(2)
    result = result.sort_values('churn_rate', ascending=False)

    return result


# =========================
# 4. Churn by segments
# =========================

churn_by_age = churn_by_segment(customers, 'age_group')
churn_by_region = churn_by_segment(customers, 'region')
churn_by_balance = churn_by_segment(customers, 'balance_segment')
churn_by_activity = churn_by_segment(customers, 'activity_status')
churn_by_products = churn_by_segment(customers, 'num_of_products')
churn_by_credit_score = churn_by_segment(customers, 'credit_score_segment')

print('\nCHURN BY AGE GROUP:')
print(churn_by_age)

print('\nCHURN BY REGION:')
print(churn_by_region)

print('\nCHURN BY BALANCE SEGMENT:')
print(churn_by_balance)

print('\nCHURN BY ACTIVITY STATUS:')
print(churn_by_activity)

print('\nCHURN BY NUMBER OF PRODUCTS:')
print(churn_by_products)

print('\nCHURN BY CREDIT SCORE SEGMENT:')
print(churn_by_credit_score)


# =========================
# 5. Enrich sales table
# =========================

sales_enriched = (
    sales
    .merge(products, on='product_id', how='left')
    .merge(managers, on='manager_id', how='left')
    .merge(
        customers[['customer_id', 'region', 'age_group', 'balance_segment', 'activity_status']],
        on='customer_id',
        how='left'
    )
)

successful_sales = sales_enriched[sales_enriched['status'] == 'Success']


# =========================
# 6. Sales by product
# =========================

sales_by_product = (
    successful_sales.groupby('product_name')
    .agg(
        sales_count=('sale_id', 'count'),
        total_sales_amount=('amount', 'sum'),
        avg_ticket=('amount', 'mean')
    )
    .reset_index()
    .sort_values('total_sales_amount', ascending=False)
)

sales_by_product['avg_ticket'] = sales_by_product['avg_ticket'].round(2)

print('\nSALES BY PRODUCT:')
print(sales_by_product)


# =========================
# 7. Conversion by channel
# =========================

conversion_by_channel = (
    sales_enriched.groupby('channel')
    .agg(
        total_attempts=('sale_id', 'count'),
        successful_sales=('status', lambda x: (x == 'Success').sum())
    )
    .reset_index()
)

conversion_by_channel['conversion_rate'] = (
    conversion_by_channel['successful_sales']
    / conversion_by_channel['total_attempts']
    * 100
).round(2)

conversion_by_channel = conversion_by_channel.sort_values('conversion_rate', ascending=False)

print('\nCONVERSION BY CHANNEL:')
print(conversion_by_channel)


# =========================
# 8. Sales by month
# =========================

sales_enriched['sale_month'] = sales_enriched['sale_date'].dt.to_period('M').astype(str)

sales_by_month = (
    successful_sales.assign(sale_month=successful_sales['sale_date'].dt.to_period('M').astype(str))
    .groupby('sale_month')
    .agg(
        sales_count=('sale_id', 'count'),
        total_sales_amount=('amount', 'sum')
    )
    .reset_index()
    .sort_values('sale_month')
)

print('\nSALES BY MONTH:')
print(sales_by_month.head())


# =========================
# 9. Manager ranking
# =========================

manager_ranking = (
    successful_sales.groupby(['manager_id', 'branch', 'city'])
    .agg(
        sales_count=('sale_id', 'count'),
        total_sales_amount=('amount', 'sum'),
        avg_ticket=('amount', 'mean')
    )
    .reset_index()
    .sort_values('total_sales_amount', ascending=False)
)

manager_ranking['avg_ticket'] = manager_ranking['avg_ticket'].round(2)

print('\nMANAGER RANKING:')
print(manager_ranking.head(10))


# =========================
# 10. Save outputs
# =========================

churn_by_age.to_csv('../reports/eda_outputs/churn_by_age_group.csv', index=False)
churn_by_region.to_csv('../reports/eda_outputs/churn_by_region.csv', index=False)
churn_by_balance.to_csv('../reports/eda_outputs/churn_by_balance_segment.csv', index=False)
churn_by_activity.to_csv('../reports/eda_outputs/churn_by_activity_status.csv', index=False)
churn_by_products.to_csv('../reports/eda_outputs/churn_by_num_of_products.csv', index=False)
churn_by_credit_score.to_csv('../reports/eda_outputs/churn_by_credit_score_segment.csv', index=False)

sales_by_product.to_csv('../reports/eda_outputs/sales_by_product.csv', index=False)
conversion_by_channel.to_csv('../reports/eda_outputs/conversion_by_channel.csv', index=False)
sales_by_month.to_csv('../reports/eda_outputs/sales_by_month.csv', index=False)
manager_ranking.to_csv('../reports/eda_outputs/manager_ranking.csv', index=False)

print('\nEDA output files saved to: ../reports/eda_outputs/')