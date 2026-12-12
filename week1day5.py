import pandas as pd

# Load the dataset (make sure the CSV is in the same folder as your script/notebook)
df = pd.read_csv('WA_Fn-UseC_-Telco-Customer-Churn.csv')
print('Dataset loaded successfully!')
# View the first 5 rows

print(df.head()) 

# Check column names, data types, and non-null counts
print('\n--- INFO ---')
df.info()

# Summary statistics for numerical columns (tenure, MonthlyCharges, etc.)

print(df.describe())

# Check the distribution of customers who churned vs. stayed
print('\n--- VALUE COUNTS (Churn) ---')
print(df['Churn'].value_counts())

# Check contract types
print('\n--- VALUE COUNTS (Contract) ---')
print(df['Contract'].value_counts())

# Make a copy so we keep the original data intact
df_clean = df.copy()

# 1. Handle hidden missing values in 'TotalCharges'
# Convert spaces/errors to NaN (Not a Number), then check how many are missing
df_clean['TotalCharges'] = pd.to_numeric(
    df_clean['TotalCharges'], errors='coerce'
)
print('Missing values per column:\n', df_clean.isnull().sum())

# Fill missing TotalCharges with 0 (since these are new customers with tenure == 0)
df_clean['TotalCharges'] = df_clean['TotalCharges'].fillna(0)

# 2. Filter rows: Get customers who churned AND pay more than $70/month
high_paying_churn = df_clean[
    (df_clean['Churn'] == 'Yes') & (df_clean['MonthlyCharges'] > 70)
]

# 3. Select specific columns to keep things clean
selected_cols = high_paying_churn[
    [
        'customerID',
        'Contract',
        'InternetService',
        'tenure',
        'MonthlyCharges',
        'TotalCharges',
    ]
]
print(selected_cols.head())

# Group by 'Contract' type and calculate average charges, average tenure, and customer count
contract_summary = (
    df_clean.groupby('Contract')
    .agg(
        total_customers=('customerID', 'count'),
        avg_monthly_charges=('MonthlyCharges', 'mean'),
        avg_total_charges=('TotalCharges', 'mean'),
        avg_tenure_months=('tenure', 'mean'),
    )
    .round(2)
    .reset_index()
)

print(contract_summary)

# Export the full cleaned dataset without the row index numbers
df_clean.to_csv('cleaned_telco_churn.csv', index=False)

#  Also export your grouped summary table
contract_summary.to_csv('contract_summary.csv', index=False)

print('Cleaned files exported successfully!')