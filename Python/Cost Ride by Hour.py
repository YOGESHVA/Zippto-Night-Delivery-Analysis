import pandas as pd
cost_rider = pd.read_csv(
    r"C:\Users\Admin\Desktop\Zepto Analysis\Data\Raw\cost_rider_by_hour.csv"
)

print("Total rows:", len(cost_rider))
print("\nColumns:", cost_rider.columns.tolist())
print("\nFirst 5 rows:")
print(cost_rider.head())

print("\nData types:")
print(cost_rider.dtypes)

print("\nMissing values:")
print(cost_rider.isnull().sum())

print("\nDuplicate rows:", cost_rider.duplicated().sum())


print("Unique hours:", cost_rider['hour'].nunique())

print("\nMissing hours:")
expected_hours = set(range(24))
actual_hours = set(cost_rider['hour'])
print(sorted(expected_hours - actual_hours))

print("\nRepeated hours:")
print(cost_rider[
    cost_rider['hour'].duplicated(keep=False)
])

print("\nAll hourly rider costs:")
print(cost_rider.to_string(index=False))

print("\nNight rider costs:")
print(cost_rider[
    cost_rider['hour'].between(0, 3)
])
cost_rider.to_csv(
    r"C:\Users\Admin\Desktop\Zepto Analysis\Data\Cleaned\cost_rider_by_hour_cleaned.csv",
    index=False
)

print("Rider cost dataset saved successfully!")
