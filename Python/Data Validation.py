import os

raw_folder = r"C:\Users\Admin\Desktop\Zepto Analysis\Data\Raw"

for file in os.listdir(raw_folder):
    print(file)

    
import os

cleaned_folder = r"C:\Users\Admin\Desktop\Zepto Analysis\Data\Cleaned"

required_files = [
    "orders_cleaned.csv",
    "customers_cleaned.csv",
    "stores_cleaned.csv",
    "riders_cleaned.csv",
    "experiment_assignment_cleaned.csv",
    "cost_rider_by_hour_cleaned.csv",
    "cost_sheet_cleaned.json"
]

for file in required_files:
    path = os.path.join(cleaned_folder, file)

    if os.path.exists(path):
        print(file, " - Found")
    else:
        print(file, " - Missing")
