# churn_analytics.py
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

print("="*60)
print("CUSTOMER SEGMENTATION & CHURN PATTERN ANALYTICS")
print("="*60)

# Load data
print("\n📂 Loading data...")
df = pd.read_csv('European_Bank.csv')
print(f"✅ Loaded {len(df)} customer records")

# ============================================
# 1. DATA CLEANING & PREPARATION
# ============================================

print("\n" + "="*60)
print("1. DATA CLEANING & PREPARATION")
print("="*60)

# Remove non-analytical fields
df_clean = df.drop(['CustomerId', 'Surname'], axis=1)

# Check for missing values
print(f"Missing values: {df_clean.isnull().sum().sum()}")

# Convert binary columns to boolean
df_clean['HasCrCard'] = df_clean['HasCrCard'].astype(bool)
df_clean['IsActiveMember'] = df_clean['IsActiveMember'].astype(bool)
df_clean['Exited'] = df_clean['Exited'].astype(bool)

print("✅ Data cleaned successfully")

# ============================================
# 2. CUSTOMER SEGMENTATION DESIGN
# ============================================

print("\n" + "="*60)
print("2. CUSTOMER SEGMENTATION DESIGN")
print("="*60)

# Age Segmentation
df_clean['Age_Group'] = pd.cut(
    df_clean['Age'],
    bins=[0, 30, 45, 60, 100],
    labels=['<30', '30-45', '46-60', '60+']
)

# Credit Score Bands
df_clean['Credit_Band'] = pd.cut(
    df_clean['CreditScore'],
    bins=[0, 600, 700, 850],
    labels=['Low', 'Medium', 'High']
)

# Tenure Groups
df_clean['Tenure_Group'] = pd.cut(
    df_clean['Tenure'],
    bins=[-1, 2, 6, 10],
    labels=['New (<3y)', 'Mid-term (3-6y)', 'Long-term (7-10y)']
)

# Balance Segments
def balance_segment(balance):
    if balance == 0:
        return 'Zero Balance'
    elif balance < 50000:
        return 'Low Balance'
    else:
        return 'High Balance'

df_clean['Balance_Segment'] = df_clean['Balance'].apply(balance_segment)

print("✅ Segmentation complete")
print(f"   - Age Groups: {df_clean['Age_Group'].nunique()}")
print(f"   - Credit Bands: {df_clean['Credit_Band'].nunique()}")
print(f"   - Tenure Groups: {df_clean['Tenure_Group'].nunique()}")
print(f"   - Balance Segments: {df_clean['Balance_Segment'].nunique()}")

# ============================================
# 3. CHURN DISTRIBUTION ANALYSIS
# ============================================

print("\n" + "="*60)
print("3. CHURN DISTRIBUTION ANALYSIS")
print("="*60)

# Overall churn rate
total_churn = df_clean['Exited'].sum()
churn_rate = (total_churn / len(df_clean)) * 100
print(f"📊 Overall Churn Rate: {churn_rate:.1f}% ({total_churn} customers)")

# Segment-wise churn rates
segments = ['Geography', 'Gender', 'Age_Group', 'Credit_Band', 'Tenure_Group', 'Balance_Segment']

for segment in segments:
    print(f"\n📊 Churn by {segment}:")
    churn_by_segment = df_clean.groupby(segment)['Exited'].agg(['count', 'sum', 'mean'])
    churn_by_segment['churn_rate'] = churn_by_segment['mean'] * 100
    churn_by_segment = churn_by_segment.sort_values('churn_rate', ascending=False)
    print(churn_by_segment[['count', 'sum', 'churn_rate']].to_string(float_format='%.1f'))

# ============================================
# 4. COMPARATIVE DEMOGRAPHIC ANALYSIS
# ============================================

print("\n" + "="*60)
print("4. COMPARATIVE DEMOGRAPHIC ANALYSIS")
print("="*60)

# Geography-Age interaction
print("\n📊 Churn Rate by Geography and Age Group:")
geo_age = df_clean.groupby(['Geography', 'Age_Group'])['Exited'].mean() * 100
print(geo_age.unstack().to_string(float_format='%.1f'))

# Gender-based churn differences
print("\n📊 Churn by Gender:")
gender_churn = df_clean.groupby('Gender')['Exited'].agg(['count', 'mean'])
gender_churn['churn_rate'] = gender_churn['mean'] * 100
print(gender_churn[['count', 'churn_rate']].to_string(float_format='%.1f'))

# Financial stability vs churn
df_clean['Has_Balance'] = df_clean['Balance'] > 0
balance_churn = df_clean.groupby('Has_Balance')['Exited'].mean() * 100
print(f"\n📊 Churn: Zero Balance vs Positive Balance")
print(f"   Zero Balance: {balance_churn[False]:.1f}%")
print(f"   Positive Balance: {balance_churn[True]:.1f}%")

# ============================================
# 5. HIGH-VALUE CUSTOMER CHURN ANALYSIS
# ============================================

print("\n" + "="*60)
print("5. HIGH-VALUE CUSTOMER CHURN ANALYSIS")
print("="*60)

# Identify high-value customers (top 20% by balance)
balance_threshold = df_clean['Balance'].quantile(0.8)
df_clean['Is_High_Value'] = df_clean['Balance'] >= balance_threshold

high_value_churn = df_clean[df_clean['Is_High_Value']]['Exited'].mean() * 100
all_churn = df_clean['Exited'].mean() * 100

print(f"💰 High-Value Customer Definition: Balance ≥ {balance_threshold:,.0f}")
print(f"   High-Value Customers: {df_clean['Is_High_Value'].sum():,}")
print(f"   High-Value Churn Rate: {high_value_churn:.1f}%")
print(f"   Overall Churn Rate: {all_churn:.1f}%")
print(f"   Difference: {high_value_churn - all_churn:.1f}%")

# High-value churn by geography
print("\n📊 High-Value Churn by Geography:")
hv_geo = df_clean[df_clean['Is_High_Value']].groupby('Geography')['Exited'].mean() * 100
print(hv_geo.to_string(float_format='%.1f'))

# Balance vs Salary for churned customers
churned = df_clean[df_clean['Exited'] == True]
retained = df_clean[df_clean['Exited'] == False]

print("\n💰 Financial Profile Comparison:")
print(f"   Avg Balance (Churned): {churned['Balance'].mean():,.0f}")
print(f"   Avg Balance (Retained): {retained['Balance'].mean():,.0f}")
print(f"   Avg Salary (Churned): {churned['EstimatedSalary'].mean():,.0f}")
print(f"   Avg Salary (Retained): {retained['EstimatedSalary'].mean():,.0f}")

# ============================================
# 6. SAVE SEGMENTED DATA FOR STREAMLIT APP
# ============================================

print("\n" + "="*60)
print("6. SAVING DATA FOR STREAMLIT APP")
print("="*60)

# Save the processed data for the dashboard
df_clean.to_csv('segmented_customers.csv', index=False)

# Save summary statistics
summary = {
    'total_customers': len(df_clean),
    'churn_rate': churn_rate,
    'churned_customers': total_churn,
    'retained_customers': len(df_clean) - total_churn,
    'high_value_churn_rate': high_value_churn,
    'high_value_threshold': balance_threshold,
    'avg_age': df_clean['Age'].mean(),
    'avg_tenure': df_clean['Tenure'].mean(),
    'avg_balance': df_clean['Balance'].mean(),
}

summary_df = pd.DataFrame([summary])
summary_df.to_csv('summary_stats.csv', index=False)

# Save segment-wise churn for the app
segment_churn = {}
for segment in segments:
    segment_churn[segment] = df_clean.groupby(segment)['Exited'].agg(['count', 'mean'])
    segment_churn[segment]['churn_rate'] = segment_churn[segment]['mean'] * 100
    segment_churn[segment].to_csv(f'segment_{segment}.csv')

print("✅ Data saved for Streamlit dashboard")

print("\n" + "="*60)
print("✅ ANALYTICS COMPLETE!")
print("="*60)
print("\nFiles created:")
print("  - segmented_customers.csv")
print("  - summary_stats.csv")
print("  - segment_*.csv files")
print("\nNow run: streamlit run segment_app.py")