# Data Dictionary

## customers

| Column | Description |
|---|---|
| customer_id | Unique customer identifier |
| credit_score | Customer credit score |
| region | Customer region |
| gender | Customer gender |
| age | Customer age |
| tenure | Number of years the customer has been with the bank |
| balance | Customer account balance |
| num_of_products | Number of bank products used by the customer |
| has_cr_card | Whether the customer has a credit card |
| is_active_member | Whether the customer is an active bank customer |
| estimated_salary | Estimated customer salary |
| churn_flag | 1 if customer churned, 0 otherwise |
| age_group | Customer age segment |
| balance_segment | Customer balance segment |
| salary_segment | Customer salary segment |
| credit_score_segment | Customer credit score segment |
| activity_status | Active or inactive customer status |
| card_status | Credit card ownership status |
| churn_status | Churned or stayed status |

---

## products

| Column | Description |
|---|---|
| product_id | Unique product identifier |
| product_name | Banking product name |
| product_type | Product category |
| revenue_proxy | Estimated revenue value used for analysis |

---

## managers

| Column | Description |
|---|---|
| manager_id | Unique manager identifier |
| branch | Branch name |
| city | Branch city |
| experience_months | Manager experience in months |

---

## sales

| Column | Description |
|---|---|
| sale_id | Unique sales attempt identifier |
| customer_id | Customer identifier |
| product_id | Product identifier |
| manager_id | Manager identifier |
| sale_date | Date of sales attempt |
| channel | Sales channel |
| status | Sales result: Success, Declined, or Pending |
| amount | Sales amount |