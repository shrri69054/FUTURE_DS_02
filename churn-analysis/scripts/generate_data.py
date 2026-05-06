"""
Customer Churn Dataset Generator
Simulates realistic Telco-style churn data for analysis
"""
import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

np.random.seed(42)
random.seed(42)

N = 7043  # Match Telco dataset size

def generate_customer_data(n):
    genders = np.random.choice(['Male', 'Female'], n)
    senior = np.random.choice([0, 1], n, p=[0.84, 0.16])
    partners = np.random.choice(['Yes', 'No'], n, p=[0.48, 0.52])
    dependents = np.where(partners == 'Yes',
                          np.random.choice(['Yes', 'No'], n, p=[0.40, 0.60]),
                          np.random.choice(['Yes', 'No'], n, p=[0.10, 0.90]))

    tenure = np.random.exponential(scale=32, size=n).clip(1, 72).astype(int)
    
    phone_service = np.random.choice(['Yes', 'No'], n, p=[0.90, 0.10])
    multiple_lines = np.where(phone_service == 'Yes',
                               np.random.choice(['Yes', 'No'], n, p=[0.42, 0.58]),
                               'No phone service')

    internet_service = np.random.choice(['DSL', 'Fiber optic', 'No'], n, p=[0.34, 0.44, 0.22])

    def internet_addon(has_internet, yes_p=0.30):
        return np.where(has_internet != 'No',
                        np.random.choice(['Yes', 'No'], n, p=[yes_p, 1-yes_p]),
                        'No internet service')

    online_security = internet_addon(internet_service, 0.28)
    online_backup = internet_addon(internet_service, 0.34)
    device_protection = internet_addon(internet_service, 0.34)
    tech_support = internet_addon(internet_service, 0.29)
    streaming_tv = internet_addon(internet_service, 0.38)
    streaming_movies = internet_addon(internet_service, 0.39)

    contract = np.random.choice(['Month-to-month', 'One year', 'Two year'], n, p=[0.55, 0.21, 0.24])
    paperless_billing = np.random.choice(['Yes', 'No'], n, p=[0.59, 0.41])
    payment_method = np.random.choice(
        ['Electronic check', 'Mailed check', 'Bank transfer (automatic)', 'Credit card (automatic)'],
        n, p=[0.34, 0.23, 0.22, 0.21])

    # Monthly charges based on services
    base_charge = np.where(internet_service == 'No', 20,
                  np.where(internet_service == 'DSL', 45, 70))
    addon_charge = (
        (multiple_lines == 'Yes').astype(int) * 10 +
        (online_security == 'Yes').astype(int) * 8 +
        (online_backup == 'Yes').astype(int) * 9 +
        (device_protection == 'Yes').astype(int) * 9 +
        (tech_support == 'Yes').astype(int) * 10 +
        (streaming_tv == 'Yes').astype(int) * 10 +
        (streaming_movies == 'Yes').astype(int) * 11
    )
    monthly_charges = (base_charge + addon_charge + np.random.normal(0, 3, n)).round(2)
    total_charges = (monthly_charges * tenure + np.random.normal(0, 5, n)).clip(0).round(2)

    # Churn probability model
    churn_prob = (
        0.05 +
        0.25 * (contract == 'Month-to-month').astype(float) +
        0.15 * (internet_service == 'Fiber optic').astype(float) +
        -0.10 * (online_security == 'Yes').astype(float) +
        -0.10 * (tech_support == 'Yes').astype(float) +
        -0.15 * (tenure > 36).astype(float) +
        0.08 * (payment_method == 'Electronic check').astype(float) +
        0.05 * (senior == 1).astype(float)
    ).clip(0, 1)
    churn = np.random.binomial(1, churn_prob).astype(bool)
    churn_label = np.where(churn, 'Yes', 'No')

    # Signup dates (for cohort analysis)
    base_date = datetime(2024, 1, 1)
    signup_dates = [base_date - timedelta(days=int(t * 30.4)) for t in tenure]
    signup_months = [d.strftime('%Y-%m') for d in signup_dates]

    # Customer IDs
    customer_ids = [f'C{str(i+1).zfill(5)}' for i in range(n)]

    df = pd.DataFrame({
        'customerID': customer_ids,
        'gender': genders,
        'SeniorCitizen': senior,
        'Partner': partners,
        'Dependents': dependents,
        'tenure': tenure,
        'SignupMonth': signup_months,
        'PhoneService': phone_service,
        'MultipleLines': multiple_lines,
        'InternetService': internet_service,
        'OnlineSecurity': online_security,
        'OnlineBackup': online_backup,
        'DeviceProtection': device_protection,
        'TechSupport': tech_support,
        'StreamingTV': streaming_tv,
        'StreamingMovies': streaming_movies,
        'Contract': contract,
        'PaperlessBilling': paperless_billing,
        'PaymentMethod': payment_method,
        'MonthlyCharges': monthly_charges,
        'TotalCharges': total_charges,
        'Churn': churn_label
    })
    return df

if __name__ == '__main__':
    df = generate_customer_data(N)
    df.to_csv('/home/claude/churn-analysis/data/telco_churn.csv', index=False)
    print(f"Dataset generated: {len(df)} rows")
    print(f"Churn rate: {df['Churn'].value_counts(normalize=True)['Yes']:.1%}")
    print(df.head())
