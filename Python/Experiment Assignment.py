import pandas as pd

experiment = pd.read_csv(
    r"C:\Users\Admin\Desktop\Zepto Analysis\Data\Raw\experiment_assignment.csv"
)

print("Total rows:", len(experiment))
print("\nColumns:", experiment.columns.tolist())

print("\nFirst 5 rows:")
print(experiment.head())

print("\nData types:")
print(experiment.dtypes)

print("\nMissing values:")
print(experiment.isnull().sum())

print("\nDuplicate rows:", experiment.duplicated().sum())

#Step 1: Check customer IDs and experiment groups
print("Total assignment records:", len(experiment))

print(
    "Unique customers:",
    experiment['customer_id'].nunique()
)

print("\nRepeated customer IDs:")
print(
    experiment[
        experiment['customer_id'].duplicated(keep=False)
    ]
)

print("\nExperiment group distribution:")
print(experiment['experiment_group'].value_counts())

print("\nAssignment dates:")
print(experiment['assigned_at'].value_counts())

print("\nUnique experiment groups:")
print(experiment['experiment_group'].unique())

experiment['assigned_at'] = pd.to_datetime(
    experiment['assigned_at'],
    errors='coerce'
)

experiment.to_csv(
    r"C:\Users\Admin\Desktop\Zepto Analysis\Data\Cleaned\experiment_assignment_cleaned.csv",
    index=False
)

print("Experiment dataset saved successfully!")


