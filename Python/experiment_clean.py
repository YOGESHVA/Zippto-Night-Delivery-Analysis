import pandas as pd
import sys
print("Python executable:", sys.executable)



file_path = r"C:\Users\Admin\Desktop\Zepto Analysis\Data\Cleaned\experiment_customer_level.csv"

experiment = pd.read_csv(file_path)

print("Total customers:", len(experiment))

print("\nFirst 5 records:")
print(experiment.head())

print("\nExperiment groups:")
print(experiment['experiment_group'].value_counts())


# Calculate conversion for each experiment group

conversion = experiment.groupby('experiment_group').agg(
    assigned_users=('customer_id', 'count'),
    converted_customers=('converted', 'sum')
)

conversion['conversion_rate'] = (
    conversion['converted_customers']
    / conversion['assigned_users']
) * 100

conversion['conversion_rate'] = conversion['conversion_rate'].round(2)

print(conversion)

#M4 – Step 6: Statistical Significance Test
#Now we need to determine whether this conversion-rate difference is statistically significant.

#We'll use a two-proportion z-test.

from statsmodels.stats.proportion import proportions_ztest

successes = [
    4426,  # Control converted customers
    4542   # Free delivery converted customers
]

sample_sizes = [
    20902,  # Control assigned users
    21098   # Free delivery assigned users
]

z_stat, p_value = proportions_ztest(
    successes,
    sample_sizes
)

print("Z-statistic:", round(z_stat, 4))
print("P-value:", round(p_value, 4))

if p_value < 0.05:
    print("Result: Statistically significant")
else:
    print("Result: Not statistically significant")


#M4 – Next step: Calculate the 95% confidence interval

import math

control_rate = 4426 / 20902
free_rate = 4542 / 21098

difference = free_rate - control_rate

se = math.sqrt(
    (free_rate * (1 - free_rate) / 21098) +
    (control_rate * (1 - control_rate) / 20902)
)

lower = difference - 1.96 * se
upper = difference + 1.96 * se

print("Conversion difference:", round(difference * 100, 2), "%")
print("95% CI lower:", round(lower * 100, 2), "%")
print("95% CI upper:", round(upper * 100, 2), "%")


#M4 – Step 7: Night orders per assigned customer
#This measures whether free delivery encouraged customers to place more night orders, including customers who placed zero orders.

frequency = experiment.groupby('experiment_group').agg(
    assigned_users=('customer_id', 'count'),
    total_night_orders=('night_delivered_orders', 'sum'),
    average_orders_per_user=('night_delivered_orders', 'mean'),
    median_orders_per_user=('night_delivered_orders', 'median')
)

print(frequency.round(4))

control = frequency.loc['control', 'average_orders_per_user']
free = frequency.loc['free_delivery', 'average_orders_per_user']

lift = ((free - control) / control) * 100

print("\nOrder frequency lift:", round(lift, 2), "%")


#M4 – Step 8: Display complete frequency results

print(frequency.to_string())

#M4 – Step 8: Mann–Whitney U test

from scipy.stats import mannwhitneyu

control_orders = experiment.loc[
    experiment['experiment_group'] == 'control',
    'night_delivered_orders'
]

free_orders = experiment.loc[
    experiment['experiment_group'] == 'free_delivery',
    'night_delivered_orders'
]

stat, p_value = mannwhitneyu(
    free_orders,
    control_orders,
    alternative='two-sided'
)

print("U-statistic:", round(stat, 2))
print("P-value:", round(p_value, 4))

if p_value < 0.05:
    print("Result: Statistically significant")
else:
    print("Result: Not statistically significant")

#M4 – Step 9: Compare Average Order Value (AOV)
aov = experiment.groupby('experiment_group').agg(
    total_orders=('night_delivered_orders', 'sum'),
    total_gmv=('night_delivered_gmv', 'sum')
)

aov['AOV'] = aov['total_gmv'] / aov['total_orders']

print(aov.round(2))

#M4 – Step 10: Test AOV difference

from scipy.stats import mannwhitneyu

control_gmv = experiment.loc[
    experiment['experiment_group'] == 'control',
    'night_delivered_gmv'
]

free_gmv = experiment.loc[
    experiment['experiment_group'] == 'free_delivery',
    'night_delivered_gmv'
]

stat, p_value = mannwhitneyu(
    free_gmv,
    control_gmv,
    alternative='two-sided'
)

print("U-statistic:", round(stat, 2))
print("P-value:", round(p_value, 4))

if p_value < 0.05:
    print("Result: Statistically significant")
else:
    print("Result: Not statistically significant")


