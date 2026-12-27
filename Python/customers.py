import pandas as pd
customers = pd.read_csv("C:/Users/Admin/Desktop/Zepto Analysis/Data/raw/customers.csv")
#Data Inspection
print(customers.head(5))
print(customers.tail(5))
print(customers.dtypes)
print(customers.shape)
print(customers.describe())
print(customers.info())
print(customers.columns)
#Check missing value
print(customers.isna().sum())
#check duplicates
print(customers.duplicated().sum())
#Specific column duplicated values
print(customers['customer_id'].duplicated().sum())
#If duplicate IDs exist, inspect them:
print(customers[customers['customer_id'].duplicated(keep = False)])
#To display only rows containing missing values:
print(customers[customers.isna().any(axis = 1)])
#Check unique value
print(customers.nunique())

#Data Cleaning
#Remove unwanted spaces
customers['customer_id'] = customers['customer_id'].str.strip()
print(customers)

customers['city'] = customers['city'].str.strip()
print(customers)

#Convert signup_date into date time
customers['signup_date'] = pd.to_datetime(customers['signup_date'])
print(customers)
print(customers.dtypes)
print(customers.isna().sum())
print(customers.duplicated().sum())


#Data Transfrmations
customers['signup_year'] = customers['signup_date'].dt.year

customers['signup_month'] = customers['signup_date'].dt.month

customers['signup_month_name'] = customers['signup_date'].dt.month_name()

print(customers.head())

#Save the data
customers.to_csv(
    r"C:\Users\Admin\Desktop\Zepto Analysis\Data\Cleaned\customers_cleaned.csv",
    index=False
)

print("Customers dataset saved successfully!")













