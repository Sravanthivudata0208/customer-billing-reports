import pandas as pd
import json
import os

# Paths
base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
customers_path = os.path.join(base_path, 'data', 'customers.csv')
subscriptions_path = os.path.join(base_path, 'data', 'subscriptions.csv')
payments_path = os.path.join(base_path, 'data', 'api_payments.json')
reports_path = os.path.join(base_path, 'reports')

# Create reports folder if not exists
os.makedirs(reports_path, exist_ok=True)

# Load CSVs
customers = pd.read_csv(customers_path)
subscriptions = pd.read_csv(subscriptions_path)

# Load JSON payments
with open(payments_path) as f:
    payments_data = json.load(f)
payments = pd.DataFrame(payments_data)

# Merge data
billing_data = subscriptions.merge(customers, on='CustomerID', how='left')
billing_data = billing_data.merge(payments, on='CustomerID', how='left')

# Generate individual customer reports
for cid, group in billing_data.groupby('CustomerID'):
    filename = os.path.join(reports_path, f'Customer_{cid}_Report.csv')
    group.to_csv(filename, index=False)

print("Billing reports generated successfully in the 'reports/' folder!")