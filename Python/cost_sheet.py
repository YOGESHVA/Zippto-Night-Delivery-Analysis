import json

with open(
    r"C:\Users\Admin\Desktop\Zepto Analysis\Data\Raw\cost_sheet.json",
    "r"
) as file:
    cost_sheet = json.load(file)

print(cost_sheet)
print("\nData type:", type(cost_sheet))

import json

with open(
    r"C:\Users\Admin\Desktop\Zepto Analysis\Data\Cleaned\cost_sheet_cleaned.json",
    "w"
) as file:
    json.dump(cost_sheet, file, indent=4)

print("Cost sheet saved successfully!")

