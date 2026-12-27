import pandas as pd

stores = pd.read_csv(
    r"C:\Users\Admin\Desktop\Zepto Analysis\Data\Raw\stores.csv"
)

print("Total rows:", len(stores))
print("Total columns:", len(stores.columns))

print("\nColumn names:")
print(stores.columns.tolist())

print("\nFirst 5 rows:")
print(stores.head())

print("\nData types:")
print(stores.dtypes)

print("\nMissing values:")
print(stores.isnull().sum())

print("\nDuplicate rows:", stores.duplicated().sum())


print("Total stores:", len(stores))

print(
    "Unique store IDs:",
    stores['store_id'].nunique()
)

print("\nRepeated store IDs:")
print(
    stores[stores['store_id'].duplicated(keep=False)]
)

print("\nStores by city:")
print(stores['city'].value_counts())

print("\nNight-enabled stores:")
print(stores['night_enabled'].value_counts())

stores.to_csv(
    r"C:\Users\Admin\Desktop\Zepto Analysis\Data\Cleaned\stores_cleaned.csv",
    index=False
)

print("Stores dataset saved successfully!")



