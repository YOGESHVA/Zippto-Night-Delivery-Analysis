import pandas as pd
df = pd.read_csv("C:/Users/Admin/Desktop/Zepto Analysis/Data/raw/orders.csv")
print(df.head())
print(df.tail())
print(df.dtypes)
print(df.columns)
print(df.describe())
print(df.info())

#Data viweing
print(df.isna().sum())

#Inspect the Mising values
print(df['promo_code'].head())

#We can fill the promo_code with No Promo
df['promo_code'] = df['promo_code'].fillna('No_Promo')
print(df.isna().sum())

#Check the Promo_codes
print(df['promo_code'].value_counts(dropna=False))

#Now we will inspect delivered minutes
print(df['delivered_minutes'])

# Check order status against missing delivery minutes

print(pd.crosstab(
    df['status'],
    df['delivered_minutes'].isna(),
    margins=True
))

missing_delivery = df[df['delivered_minutes'].isna()]

print(missing_delivery['status'].value_counts(dropna=False))
# Check missing delivery minutes for delivered orders

print(
    df[df['status'] == 'DELIVERED']['delivered_minutes'].isna().sum()
)

print(df.isna().sum())

#Check Exact duplicates rows
print("Duplicated_Records:",df.duplicated().sum())

#Check each row of order_id  in duplicated rows
print("Duplicated_Record order_id:",df['order_id'].duplicated(keep = False).sum())

#Display Duplicated records
duplicated_orders = df[df['order_id'].duplicated(keep = False)]
print(duplicated_orders)


#Exact duplicated records
Exact_duplicated = df[df.duplicated(keep = False)]
print("Exact_duplicated:",len(Exact_duplicated))

#Inspect repeated order IDs

# Count records for each repeated order ID

duplicate_ids = df[
    df['order_id'].duplicated(keep=False)
]

print(
    duplicate_ids.groupby('order_id').size().value_counts()
)

# Display first 20 repeated order IDs

print(
    duplicate_ids.sort_values('order_id').head(20)
)

#Now we can drop duplcaites
print(df.drop_duplicates())

#Verfiy
print("Rows after cleaning:", df.shape[0])
print("Remaining exact duplicates:", df.duplicated().sum())
print("Remaining duplicate order IDs:",
      df['order_id'].duplicated().sum())

# Remove exact duplicate rows
df = df.drop_duplicates()

# Verify the result
print("Rows after cleaning:", df.shape[0])
print("Remaining exact duplicates:", df.duplicated().sum())
print("Remaining duplicate order IDs:",
      df['order_id'].duplicated().sum())

# Find remaining repeated order IDs
duplicate_orders = df[
    df['order_id'].duplicated(keep=False)
]

# Count occurrences of each order ID
print(
    duplicate_orders.groupby('order_id')
    .size()
    .value_counts()
)

# Display first 20 repeated IDs
print(
    duplicate_orders.sort_values('order_id').head(20)
)

# Select one repeated order ID
sample_order = df[df['order_id'] == 'O0000129']

# Display all columns without truncation
print(sample_order.to_string(index=False))

print(sample_order.nunique(dropna=False))

# Select repeated order IDs
duplicate_orders = df[
    df['order_id'].duplicated(keep=False)
].copy()

# Normalize city names for comparison
duplicate_orders['city_check'] = (
    duplicate_orders['city'].str.strip().str.lower()
)

# Normalize timestamps to UTC for comparison
duplicate_orders['time_check'] = pd.to_datetime(
    duplicate_orders['created_at'],
    utc=True,
    errors='coerce'
)

# Columns that should match for the same transaction
compare_columns = [
    'customer_id',
    'store_id',
    'rider_id',
    'city_check',
    'time_check',
    'status',
    'gmv',
    'discount',
    'delivery_fee',
    'promo_code',
    'promised_minutes',
    'delivered_minutes',
    'is_test'
]

# Check differences within each order ID
comparison = duplicate_orders.groupby('order_id')[
    compare_columns
].nunique(dropna=False)

# Count how many groups have differences
print(comparison.max(axis=1).value_counts())

# Display order IDs with differences
different_orders = comparison[
    comparison.max(axis=1) > 1
]

print("Order IDs with differences:", len(different_orders))
print(different_orders.head(10))

sample_id = different_orders.index[0]

sample_records = duplicate_orders[
    duplicate_orders['order_id'] == sample_id
]

print(sample_records.to_string(index=False))

print(pd.crosstab(
    df['source_system'],
    df['created_at'].astype(str).str.strip().str.endswith('Z'),
    margins=True
))

# Convert app timestamps from IST to UTC
app_mask = df['source_system'] == 'app'

app_time = pd.to_datetime(
    df.loc[app_mask, 'created_at'],
    errors='coerce'
)

df.loc[app_mask, 'created_at_utc'] = (
    app_time.dt.tz_localize('Asia/Kolkata')
    .dt.tz_convert('UTC')
)

# Convert legacy_pos timestamps directly to UTC
legacy_mask = df['source_system'] == 'legacy_pos'

df.loc[legacy_mask, 'created_at_utc'] = pd.to_datetime(
    df.loc[legacy_mask, 'created_at'],
    utc=True,
    errors='coerce'
)

print(df[['source_system', 'created_at', 'created_at_utc']].head(10))

# Get all remaining repeated order IDs
duplicate_orders = df[
    df['order_id'].duplicated(keep=False)
].copy()

# Standardize city names for comparison
duplicate_orders['city_check'] = (
    duplicate_orders['city'].str.strip().str.lower()
)

# Use corrected UTC timestamps
duplicate_orders['time_check'] = duplicate_orders['created_at_utc']

# Columns to compare
compare_columns = [
    'customer_id',
    'store_id',
    'rider_id',
    'city_check',
    'time_check',
    'status',
    'gmv',
    'discount',
    'delivery_fee',
    'promo_code',
    'promised_minutes',
    'delivered_minutes',
    'is_test'
]

# Compare values within each order ID
comparison = duplicate_orders.groupby('order_id')[
    compare_columns
].nunique(dropna=False)

print(comparison.max(axis=1).value_counts())

different_orders = comparison[
    comparison.max(axis=1) > 1
]

print("Order IDs with differences:", len(different_orders))
print("Order IDs with matching business details:",
      len(comparison) - len(different_orders))

# Select one order ID with matching business details
matching_id = comparison[
    comparison.max(axis=1) == 1
].index[0]

# Display both records
print(
    duplicate_orders[
        duplicate_orders['order_id'] == matching_id
    ].to_string(index=False)
)

matching_ids = comparison[
    comparison.max(axis=1) == 1
].index

matching_records = duplicate_orders[
    duplicate_orders['order_id'].isin(matching_ids)
]

print(pd.crosstab(
    matching_records['order_id'],
    matching_records['source_system']
).value_counts())

matching_ids = comparison[
    comparison.max(axis=1) == 1
].index

matching_records = df[
    df['order_id'].isin(matching_ids)
]

print("Rows involved:", len(matching_records))
print("Unique order IDs:", matching_records['order_id'].nunique())
print("Potential duplicate rows to remove:",
      len(matching_records) - matching_records['order_id'].nunique())

# Keep records that are not part of matching duplicate groups
other_records = df[
    ~df['order_id'].isin(matching_ids)
]

# Keep one record per matching Order ID
matching_cleaned = (
    matching_records
    .sort_values(
        'source_system',
        key=lambda x: x.map({'app': 0, 'legacy_pos': 1})
    )
    .drop_duplicates(subset='order_id', keep='first')
)

# Combine both datasets
df = pd.concat(
    [other_records, matching_cleaned],
    ignore_index=True
)

print("Rows after duplicate cleaning:", len(df))
print("Remaining repeated Order IDs:",
      df['order_id'].duplicated().sum())

# Select one Order ID with differences
sample_id = different_orders.index[0]

# Display both records
sample_records = duplicate_orders[
    duplicate_orders['order_id'] == sample_id
]

print(sample_records.to_string(index=False))

# Identify which columns are different
for col in compare_columns:
    if sample_records[col].nunique(dropna=False) > 1:
        print(col, ":", sample_records[col].tolist())

# Get remaining repeated Order IDs
duplicate_remaining = df[
    df['order_id'].duplicated(keep=False)
].copy()

# Standardize city names
duplicate_remaining['city_check'] = (
    duplicate_remaining['city']
    .str.strip()
    .str.lower()
    .replace({
        'bombay': 'mumbai'
    })
)

# Compare business columns again
compare_columns = [
    'customer_id', 'store_id', 'rider_id',
    'city_check', 'created_at_utc',
    'status', 'gmv', 'discount', 'delivery_fee',
    'promo_code', 'promised_minutes',
    'delivered_minutes', 'is_test'
]

comparison_new = duplicate_remaining.groupby('order_id')[
    compare_columns
].nunique(dropna=False)

print(comparison_new.max(axis=1).value_counts())

print(
    "Remaining order IDs with differences:",
    (comparison_new.max(axis=1) > 1).sum()
)

print(
    "Order IDs with matching details:",
    (comparison_new.max(axis=1) == 1).sum()
)
matching_ids_new = comparison_new[
    comparison_new.max(axis=1) == 1
].index

matching_records_new = duplicate_remaining[
    duplicate_remaining['order_id'].isin(matching_ids_new)
]

sample_id = matching_ids_new[0]

print(
    matching_records_new[
        matching_records_new['order_id'] == sample_id
    ].to_string(index=False)
)

# Select the 306 matching Order IDs
matching_ids_new = comparison_new[
    comparison_new.max(axis=1) == 1
].index

# Keep all records outside these matching groups
other_records = df[
    ~df['order_id'].isin(matching_ids_new)
]

# Keep one record per matching Order ID
matching_cleaned_new = (
    duplicate_remaining[
        duplicate_remaining['order_id'].isin(matching_ids_new)
    ]
    .sort_values(
        'source_system',
        key=lambda x: x.map({'app': 0, 'legacy_pos': 1})
    )
    .drop_duplicates(subset='order_id', keep='first')
)

# Combine the records
df = pd.concat(
    [other_records, matching_cleaned_new],
    ignore_index=True
)

# Verify
print("Rows after cleaning:", len(df))
print("Remaining duplicate Order IDs:",
      df['order_id'].duplicated().sum())

# Select one of the 783 remaining Order IDs
different_ids_new = comparison_new[
    comparison_new.max(axis=1) > 1
].index

sample_id = different_ids_new[0]

# Find its records in the current dataset
sample_records = df[
    df['order_id'] == sample_id
]

print(sample_records.to_string(index=False))

# Show exactly which columns differ
for col in compare_columns:
    if sample_records[col].nunique(dropna=False) > 1:
        print(col, ":", sample_records[col].tolist())

# Create a fresh comparison dataset
duplicate_remaining = df[
    df['order_id'].duplicated(keep=False)
].copy()

# Standardize city names
city_mapping = {
    'bombay': 'mumbai',
    'hyd': 'hyderabad'
}

duplicate_remaining['city_check'] = (
    duplicate_remaining['city']
    .str.strip()
    .str.lower()
    .replace(city_mapping)
)

print(duplicate_remaining[
    ['city', 'city_check']
].drop_duplicates().to_string(index=False))

city_mapping = {
    'bombay': 'mumbai',
    'mumbai': 'mumbai',
    'hyd': 'hyderabad',
    'hyderabad': 'hyderabad',
    'bangalore': 'bengaluru',
    'bengaluru': 'bengaluru',
    'blr': 'bengaluru',
    'gurgaon': 'gurugram',
    'gurugram': 'gurugram'
}

# Standardize city names in the main dataset
df['city'] = (
    df['city']
    .str.strip()
    .str.lower()
    .replace(city_mapping)
    .str.title()
)

# Verify
print(df['city'].value_counts(dropna=False))

df['created_at_ist'] = (
    pd.to_datetime(df['created_at_utc'], utc=True)
    .dt.tz_convert('Asia/Kolkata')
)

print(df[
    ['created_at', 'created_at_utc', 'created_at_ist']
].head(10))

print("Missing IST timestamps:",
      df['created_at_ist'].isna().sum())


# Check order status counts
print(df['status'].value_counts(dropna=False))

# Inspect refunded orders
refund_df = df[df['status'] == 'REFUNDED']

print(refund_df.head(10).to_string(index=False))

# Check refund financial values
print(refund_df[['gmv', 'discount', 'delivery_fee']].describe())

# Check test and genuine order counts
print(df['is_test'].value_counts(dropna=False))

# Check test orders by status
print(pd.crosstab(
    df['is_test'],
    df['status'],
    margins=True
))

# Create dataset excluding test orders
business_df = df[df['is_test'] == False].copy()

# Verify
print("Master dataset rows:", len(df))
print("Business dataset rows:", len(business_df))
print("Remaining test orders:", business_df['is_test'].sum())

print(business_df['status'].value_counts())

#Create date and time columns
# Extract date
business_df['order_date'] = (
    business_df['created_at_ist'].dt.date
)

# Extract hour
business_df['order_hour'] = (
    business_df['created_at_ist'].dt.hour
)

# Extract day name
business_df['day_name'] = (
    business_df['created_at_ist'].dt.day_name()
)

# Create night/day classification
business_df['hour_band'] = business_df['order_hour'].apply(
    lambda x: 'Night' if 0 <= x < 4 else 'Day'
)

# Verify
print(business_df[
    ['created_at_ist', 'order_date',
     'order_hour', 'day_name', 'hour_band']
].head(10))

print(business_df['hour_band'].value_counts())

print(pd.crosstab(
    business_df['hour_band'],
    business_df['status'],
    margins=True
))

business_df['order_week'] = (
    business_df['created_at_ist']
    .dt.tz_localize(None)
    .dt.to_period('W')
    .astype(str)
)


business_df['is_since_launch'] = (
    business_df['created_at_ist'] >=
    pd.Timestamp('2026-09-28', tz='Asia/Kolkata')
)

print(business_df[
    ['created_at_ist', 'order_week', 'is_since_launch']
].head(10))

print("Orders since launch:")
print(business_df['is_since_launch'].value_counts())

business_df['order_week'] = (
    business_df['created_at_ist']
    .dt.tz_localize(None)
    .dt.to_period('W')
    .astype(str)
)



print("Missing weeks:", business_df['order_week'].isna().sum())
print("Orders since launch:", business_df['is_since_launch'].sum())

duplicate_orders = df[
    df['order_id'].duplicated(keep=False)
].copy()

print("Rows with repeated order IDs:", len(duplicate_orders))
print("Unique repeated order IDs:",
      duplicate_orders['order_id'].nunique())

print(
    duplicate_orders[
        duplicate_orders['order_id'] == 'O0000887'
    ].to_string(index=False)
)

check_columns = [
    'customer_id',
    'store_id',
    'rider_id',
    'city',
    'created_at_utc',
    'status',
    'gmv',
    'discount',
    'delivery_fee',
    'promised_minutes',
    'delivered_minutes',
    'is_test'
]

comparison = duplicate_orders.groupby('order_id')[
    check_columns
].nunique(dropna=False)

matching_ids = comparison[
    comparison.max(axis=1) == 1
].index

different_ids = comparison[
    comparison.max(axis=1) > 1
].index

print("Matching duplicate IDs:", len(matching_ids))
print("IDs with conflicting details:", len(different_ids))

print(pd.crosstab(
    duplicate_orders['order_id'],
    duplicate_orders['source_system']
).value_counts())

other_records = df[
    ~df['order_id'].isin(matching_ids)
].copy()

matching_records = duplicate_orders[
    duplicate_orders['order_id'].isin(matching_ids)
].copy()

matching_cleaned = (
    matching_records
    .sort_values(
        'source_system',
        key=lambda x: x.map({
            'app': 0,
            'legacy_pos': 1
        })
    )
    .drop_duplicates(
        subset='order_id',
        keep='first'
    )
)

df = pd.concat(
    [other_records, matching_cleaned],
    ignore_index=True
)

print("Rows after duplicate cleaning:", len(df))
print("Remaining duplicate order IDs:",
      df['order_id'].duplicated().sum())

business_df = df[df['is_test'] == False].copy()

print("Cleaned master rows:", len(df))
print("Business dataset rows:", len(business_df))
print("Test orders remaining:", business_df['is_test'].sum())
print("\nStatus counts:")
print(business_df['status'].value_counts())

# STEP 1: Create business dataset
business_df = df[df['is_test'] == False].copy()


# STEP 2: Create date columns
business_df['order_date'] = (
    business_df['created_at_ist'].dt.date
)

business_df['order_hour'] = (
    business_df['created_at_ist'].dt.hour
)

business_df['day_name'] = (
    business_df['created_at_ist'].dt.day_name()
)


# STEP 3: Create Day/Night classification
business_df['hour_band'] = business_df['order_hour'].apply(
    lambda x: 'Night' if 0 <= x < 4 else 'Day'
)


# STEP 4: Create weekly column
business_df['order_week'] = (
    business_df['created_at_ist']
    .dt.tz_localize(None)
    .dt.to_period('W')
    .astype(str)
)


# STEP 5: Create launch-period column
business_df['is_since_launch'] = (
    business_df['created_at_ist'] >=
    pd.Timestamp('2026-09-28', tz='Asia/Kolkata')
)


# STEP 6: Verify results
print("\nSince launch:")
print(business_df['is_since_launch'].value_counts())

print("\nNight and Day orders:")
print(business_df['hour_band'].value_counts())

print("\nMissing values:")
print(
    business_df[
        ['created_at_ist', 'order_week',
         'is_since_launch', 'hour_band']
    ].isna().sum()
)



import pandas as pd

file_path = r"C:\Users\Admin\Desktop\Zepto Analysis\Data\Cleaned\orders_cleaned.csv"

orders = pd.read_csv(file_path)

print("Total rows:", len(orders))

print("Duplicate order IDs:", orders['order_id'].duplicated().sum())

print("Duplicate order ID groups:",
      orders.loc[orders['order_id'].duplicated(keep=False), 'order_id'].nunique())

import pandas as pd

file_path = r"C:\Users\Admin\Desktop\Zepto Analysis\Data\Raw\orders.csv"

raw_orders = pd.read_csv(file_path)

print(raw_orders['source_system'].value_counts(dropna=False))
