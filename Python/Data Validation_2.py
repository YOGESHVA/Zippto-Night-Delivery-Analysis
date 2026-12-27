import pandas as pd

file_path = r"C:\Users\Admin\Desktop\Zepto Analysis\Data\Cleaned\orders_cleaned.csv"

check_df = pd.read_csv(file_path, nrows=5)

print("Total columns:", len(check_df.columns))

print("\nAll column names:")
print(check_df.columns.tolist())

print("\nDuplicate column names:")
print(check_df.columns[check_df.columns.duplicated()].tolist())

import pandas as pd

file_path = r"C:\Users\Admin\Desktop\Zepto Analysis\Data\Cleaned\orders_cleaned.csv"

# Load cleaned orders
orders = pd.read_csv(file_path, low_memory=False)

# Convert Boolean columns into MySQL-compatible values
for column in ['is_test', 'is_since_launch']:
    orders[column] = (
        orders[column]
        .astype(str)
        .str.strip()
        .str.lower()
        .map({'true': 1, 'false': 0})
    )

# Check results
print("Total rows:", len(orders))
print("Total columns:", len(orders.columns))

print("\nBoolean column values:")
print(orders[['is_test', 'is_since_launch']].head())

print("\nMissing values:")
print(orders[['is_test', 'is_since_launch']].isnull().sum())

print("\nUnique values:")
print(orders[['is_test', 'is_since_launch']].nunique())

# Save corrected file
orders.to_csv(file_path, index=False)

print("\nOrders CSV updated successfully!")

file_path = r"C:\Users\Admin\Desktop\Zepto Analysis\Data\Cleaned\orders_cleaned.csv"

with open(file_path, "r", encoding="utf-8") as file:
    for i in range(3):
        print(file.readline())


import pandas as pd

file_path = r"C:\Users\Admin\Desktop\Zepto Analysis\Data\Cleaned\orders_cleaned.csv"

orders = pd.read_csv(file_path, low_memory=False)

print("Boolean columns:")
print(orders[['is_test', 'is_since_launch']].value_counts(dropna=False).head(10))

print("\nMissing values:")
print(orders[['is_test', 'is_since_launch']].isnull().sum())

print("\nTimestamp examples:")
print(orders[['created_at_utc', 'created_at_ist']].head())

import pandas as pd

file_path = r"C:\Users\Admin\Desktop\Zepto Analysis\Data\Cleaned\orders_cleaned.csv"

orders = pd.read_csv(file_path, low_memory=False)

# All records are business orders; test orders were already removed
orders['is_test'] = 0

# Convert timestamps to proper timezone-aware values
orders['created_at_utc'] = pd.to_datetime(
    orders['created_at_utc'], utc=True
)

orders['created_at_ist'] = pd.to_datetime(
    orders['created_at_ist'], utc=True
).dt.tz_convert('Asia/Kolkata')

# Calculate since-launch flag using IST
launch_date = pd.Timestamp('2026-09-28', tz='Asia/Kolkata')

orders['is_since_launch'] = (
    orders['created_at_ist'] >= launch_date
).astype(int)

# Remove timezone information for MySQL DATETIME
orders['created_at_utc'] = (
    orders['created_at_utc'].dt.tz_localize(None)
)

orders['created_at_ist'] = (
    orders['created_at_ist'].dt.tz_localize(None)
)

# Save corrected CSV
orders.to_csv(file_path, index=False)

# Validate
print("Total rows:", len(orders))

print("\nBoolean columns:")
print(orders[['is_test', 'is_since_launch']].head())

print("\nMissing values:")
print(orders[['is_test', 'is_since_launch']].isnull().sum())

print("\nTimestamp columns:")
print(orders[['created_at_utc', 'created_at_ist']].head())

print("\nOrders CSV corrected successfully!")

print("Total rows:", len(orders))
print("\nColumn count:", len(orders.columns))

print("\nBoolean columns:")
print(orders[['is_test', 'is_since_launch']].value_counts())

print("\nMissing values:")
print(orders[['is_test', 'is_since_launch']].isnull().sum())

print("\nSince-launch counts:")
print(orders['is_since_launch'].value_counts())


import pandas as pd

file_path = r"C:\Users\Admin\Desktop\Zepto Analysis\Data\Cleaned\customers_cleaned.csv"

customers = pd.read_csv(file_path)

print("Columns:")
print(customers.columns.tolist())

print("\nData types:")
print(customers.dtypes)

print("\nFirst 5 rows:")
print(customers.head())


import pandas as pd

file_path = r"C:\Users\Admin\Desktop\Zepto Analysis\Data\Cleaned\stores_cleaned.csv"

stores = pd.read_csv(file_path)

print("Columns:")
print(stores.columns.tolist())

print("\nData types:")
print(stores.dtypes)

print("\nFirst 5 rows:")
print(stores.head())

import pandas as pd

file_path = r"C:\Users\Admin\Desktop\Zepto Analysis\Data\Cleaned\riders_cleaned.csv"

riders = pd.read_csv(file_path)

print("Columns:")
print(riders.columns.tolist())

print("\nData types:")
print(riders.dtypes)

print("\nFirst 5 rows:")
print(riders.head())

import pandas as pd

file_path = r"C:\Users\Admin\Desktop\Zepto Analysis\Data\Cleaned\experiment_assignment_cleaned.csv"

experiment = pd.read_csv(file_path)

print("Columns:")
print(experiment.columns.tolist())

print("\nData types:")
print(experiment.dtypes)

print("\nFirst 5 rows:")
print(experiment.head())

import pandas as pd

file_path = r"C:\Users\Admin\Desktop\Zepto Analysis\Data\Cleaned\customers_cleaned.csv"

df = pd.read_csv(file_path)

print(df.columns.tolist())
print(df.head())

import pandas as pd

file_path = r"C:\Users\Admin\Desktop\Zepto Analysis\Data\Cleaned\cost_rider_by_hour_cleaned.csv"

df = pd.read_csv(file_path)

print(df.columns.tolist())
print(df.head())

import pandas as pd

file_path = r"C:\Users\Admin\Desktop\Zepto Analysis\Data\Cleaned\cost_rider_by_hour_cleaned.csv"

df = pd.read_csv(file_path)

print("Columns:", df.columns.tolist())
print(df.head())
