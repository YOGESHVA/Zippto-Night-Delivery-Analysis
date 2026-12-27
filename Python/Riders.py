import pandas as pd

riders = pd.read_csv(
    r"C:\Users\Admin\Desktop\Zepto Analysis\Data\Raw\riders.csv"
)

print("Total rows:", len(riders))
print("\nColumns:", riders.columns.tolist())

print("\nFirst 5 rows:")
print(riders.head())

print("\nData types:")
print(riders.dtypes)

print("\nMissing values:")
print(riders.isnull().sum())

print("\nDuplicate rows:", riders.duplicated().sum())

#Step 1: Check rider IDs and city distribution
print("Total riders:", len(riders))

print("Unique rider IDs:", riders['rider_id'].nunique())

print("\nRepeated rider IDs:")
print(
    riders[riders['rider_id'].duplicated(keep=False)]
)

print("\nRiders by city:")
print(riders['city'].value_counts())

#Saved Clean DataSet
riders.to_csv(
    r"C:\Users\Admin\Desktop\Zepto Analysis\Data\Cleaned\riders_cleaned.csv",
    index=False
)

print("Riders dataset saved successfully!")


