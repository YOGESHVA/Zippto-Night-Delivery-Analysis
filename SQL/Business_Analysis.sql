create database zippto_analysis;
use zippto_analysis;
CREATE TABLE orders (
    order_id VARCHAR(20) PRIMARY KEY,
    customer_id VARCHAR(20),
    store_id VARCHAR(20),
    rider_id VARCHAR(20),
    city VARCHAR(50),
    created_at VARCHAR(50),
    source_system VARCHAR(30),
    status VARCHAR(20),
    gmv DECIMAL(12,2),
    discount DECIMAL(12,2),
    delivery_fee DECIMAL(12,2),
    promo_code VARCHAR(50),
    promised_minutes INT,
    delivered_minutes DECIMAL(10,2),
    is_test BOOLEAN,
    created_at_utc DATETIME,
    created_at_ist DATETIME,
    order_date DATE,
    order_hour INT,
    day_name VARCHAR(20),
    hour_band VARCHAR(10),
    order_week VARCHAR(30),
    is_since_launch BOOLEAN
);

SELECT COUNT(*) AS existing_rows
FROM orders;
truncate table orders;

SHOW VARIABLES LIKE 'local_infile';

SET GLOBAL local_infile = 1;

SHOW VARIABLES LIKE 'local_infile';

LOAD DATA LOCAL INFILE
'C:/Users/Admin/Desktop/Zepto Analysis/Data/Cleaned/orders_cleaned.csv'
INTO TABLE orders
FIELDS TERMINATED BY ','
OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 LINES
(
    order_id,
    customer_id,
    store_id,
    rider_id,
    city,
    created_at,
    source_system,
    status,
    gmv,
    discount,
    delivery_fee,
    promo_code,
    promised_minutes,
    delivered_minutes,
    is_test,
    created_at_utc,
    created_at_ist,
    order_date,
    order_hour,
    day_name,
    hour_band,
    order_week,
    is_since_launch
);

SELECT
    COUNT(*) AS total_orders,
    COUNT(DISTINCT order_id) AS unique_orders,
    COUNT(*) - COUNT(DISTINCT order_id) AS duplicate_orders,
    SUM(is_test) AS test_orders,
    SUM(is_since_launch) AS since_launch_orders
FROM orders;

USE zippto_analysis;

CREATE TABLE customers (
    customer_id VARCHAR(20) PRIMARY KEY,
    city VARCHAR(50),
    signup_date DATE,
    signup_year INT,
    signup_month INT,
    signup_month_name VARCHAR(20)
);

-- Import Customers CSv

LOAD DATA LOCAL INFILE
'C:/Users/Admin/Desktop/Zepto Analysis/Data/Cleaned/customers_cleaned.csv'
INTO TABLE customers
FIELDS TERMINATED BY ','
OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 LINES
(
    customer_id,
    city,
    signup_date,
    signup_year,
    signup_month,
    signup_month_name
);

SELECT
    COUNT(*) AS total_customers,
    COUNT(DISTINCT customer_id) AS unique_customers,
    COUNT(*) - COUNT(DISTINCT customer_id) AS duplicate_customers,
    SUM(customer_id IS NULL) AS missing_customer_ids
FROM customers;

SELECT *
FROM customers
LIMIT 10;

USE zippto_analysis;

CREATE TABLE stores (
    store_id VARCHAR(20) PRIMARY KEY,
    city VARCHAR(50),
    night_enabled BOOLEAN
);

-- Import Stores CSV
LOAD DATA LOCAL INFILE
'C:/Users/Admin/Desktop/Zepto Analysis/Data/Cleaned/stores_cleaned.csv'
INTO TABLE stores
FIELDS TERMINATED BY ','
OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 LINES
(
    store_id,
    city,
    @night_enabled
)
SET night_enabled = CASE
    WHEN LOWER(@night_enabled) = 'true' THEN 1
    WHEN LOWER(@night_enabled) = 'false' THEN 0
    ELSE NULL
END;
SELECT
    COUNT(*) AS total_stores,
    COUNT(DISTINCT store_id) AS unique_stores,
    SUM(night_enabled = 1) AS night_enabled_stores,
    SUM(night_enabled = 0) AS day_only_stores
FROM stores;
SELECT
    night_enabled,
    COUNT(*) AS store_count
FROM stores
GROUP BY night_enabled;
SELECT store_id, city, night_enabled
FROM stores
LIMIT 10;

TRUNCATE TABLE stores;

LOAD DATA LOCAL INFILE
'C:/Users/Admin/Desktop/Zepto Analysis/Data/Cleaned/stores_cleaned.csv'
INTO TABLE stores
FIELDS TERMINATED BY ','
OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 LINES
(
    store_id,
    city,
    @night_enabled
)
SET night_enabled =
    CASE
        WHEN LOWER(TRIM(REPLACE(@night_enabled, '\r', ''))) = 'true' THEN 1
        WHEN LOWER(TRIM(REPLACE(@night_enabled, '\r', ''))) = 'false' THEN 0
        ELSE NULL
    END;
SELECT
    night_enabled,
    COUNT(*) AS store_count
FROM stores
GROUP BY night_enabled;

USE zippto_analysis;

CREATE TABLE riders (
    rider_id VARCHAR(20) PRIMARY KEY,
    city VARCHAR(50)
);

LOAD DATA LOCAL INFILE
'C:/Users/Admin/Desktop/Zepto Analysis/Data/Cleaned/riders_cleaned.csv'
INTO TABLE riders
FIELDS TERMINATED BY ','
OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 LINES
(
    rider_id,
    city
);

SELECT
    COUNT(*) AS total_riders,
    COUNT(DISTINCT rider_id) AS unique_riders,
    SUM(city = 'Bengaluru') AS bengaluru_riders,
    SUM(city = 'Mumbai') AS mumbai_riders,
    SUM(city = 'Gurugram') AS gurugram_riders,
    SUM(city = 'Hyderabad') AS hyderabad_riders
FROM riders;

SELECT
    rider_id,
    city,
    LENGTH(city) AS city_length
FROM riders
LIMIT 15;

UPDATE riders
SET city = TRIM(REPLACE(city, '\r', ''));

SELECT
    city,
    COUNT(*) AS rider_count
FROM riders
GROUP BY city
ORDER BY city;

SELECT
    COUNT(*) AS total_riders,
    COUNT(DISTINCT rider_id) AS unique_riders
FROM riders;

SELECT city, COUNT(*) AS rider_count
FROM riders
GROUP BY city
ORDER BY city;

USE zippto_analysis;

CREATE TABLE experiment_assignment (
    customer_id VARCHAR(20) PRIMARY KEY,
    experiment_group VARCHAR(30),
    assigned_at DATE
);

LOAD DATA LOCAL INFILE
'C:/Users/Admin/Desktop/Zepto Analysis/Data/Cleaned/experiment_assignment_cleaned.csv'
INTO TABLE experiment_assignment
FIELDS TERMINATED BY ','
OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 LINES
(
    customer_id,
    experiment_group,
    assigned_at
);

SELECT
    COUNT(*) AS total_assignments,
    COUNT(DISTINCT customer_id) AS unique_customers,
    SUM(experiment_group = 'control') AS control_customers,
    SUM(experiment_group = 'free_delivery') AS free_delivery_customers
FROM experiment_assignment;

SELECT COUNT(*) AS total_rows
FROM experiment_assignment;

SELECT experiment_group, COUNT(*) AS customer_count
FROM experiment_assignment
GROUP BY experiment_group;

SELECT *
FROM experiment_assignment
LIMIT 5;

SELECT COUNT(*) AS total_rows
FROM experiment_assignment;

SELECT experiment_group, COUNT(*) AS customer_count
FROM experiment_assignment
GROUP BY experiment_group;

SELECT
    experiment_group,
    COUNT(*) AS customer_count
FROM experiment_assignment
GROUP BY experiment_group;

USE zippto_analysis;

show tables;

USE zippto_analysis;

CREATE TABLE cost_rider_by_hour (
    hour INT PRIMARY KEY,
    rider_cost_per_order DECIMAL(10,2)
);

LOAD DATA LOCAL INFILE
'C:/Users/Admin/Desktop/Zepto Analysis/Data/Cleaned/cost_rider_by_hour_cleaned.csv'
INTO TABLE cost_rider_by_hour
FIELDS TERMINATED BY ','
OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 LINES
(hour, rider_cost_per_order);
SELECT COUNT(*) AS total_rows
FROM cost_rider_by_hour;

SELECT *
FROM cost_rider_by_hour
ORDER BY hour;

SELECT COUNT(*) AS total_rows
FROM cost_rider_by_hour;

SHOW TABLES;

SELECT COUNT(*) AS total_orders
FROM orders;

SELECT COUNT(*) AS total_customers
FROM customers;

SELECT COUNT(*) AS total_experiment_assignments
FROM experiment_assignment;

SELECT COUNT(*) AS total_stores
FROM stores;

SELECT COUNT(*) AS total_riders
FROM riders;

SELECT COUNT(*) AS total_cost_records
FROM cost_rider_by_hour;

-- Questions 

-- How many delivered orders are there after cleaning across all 16 weeks?
SELECT COUNT(*) AS total_delivered_orders
FROM orders
WHERE status = 'DELIVERED';

-- What is the net GMV (GMV minus refunds) by city since launch? Rank the cities from highest to lowest.
SELECT
    city,
    ROUND(SUM(gmv), 2) AS net_gmv
FROM orders
WHERE is_since_launch = 1
GROUP BY city
ORDER BY net_gmv DESC;

-- Question 3: Night Orders Share
-- What percentage of total orders since launch were placed during  the night (12 AM to before 4 AM)?
select * from orders;

SELECT
    COUNT(*) AS total_orders,
    SUM(CASE
        WHEN hour_band = 'Night' THEN 1
        ELSE 0
    END) AS night_orders,
    ROUND(
        100.0 * SUM(CASE
            WHEN hour_band = 'Night' THEN 1
            ELSE 0
        END) / COUNT(*),
        2
    ) AS night_order_share_pct
FROM orders
WHERE is_since_launch = 1;

-- Question 4: Average Order Value (AOV) — Night vs Day
-- What is the average order value (GMV) for delivered night orders compared with delivered day orders since launch?
SELECT
    hour_band,
    COUNT(*) AS delivered_orders,
    ROUND(AVG(gmv), 2) AS average_order_value
FROM orders
WHERE is_since_launch = 1
  AND status = 'DELIVERED'
GROUP BY hour_band
ORDER BY hour_band;

-- Question 5: On-Time Delivery Percentage — Night vs Day
-- What percentage of delivered orders reached customers within the promised delivery time 
-- during night and day hours since launch?
SELECT
    hour_band,
    COUNT(*) AS total_delivered_orders,
    SUM(
        CASE
            WHEN delivered_minutes <= promised_minutes THEN 1
            ELSE 0
        END
    ) AS on_time_orders,
    ROUND(
        100.0 * SUM(
            CASE
                WHEN delivered_minutes <= promised_minutes THEN 1
                ELSE 0
            END
        ) / COUNT(*),
        2
    ) AS on_time_percentage
FROM orders
WHERE is_since_launch = 1
  AND status = 'DELIVERED'
GROUP BY hour_band
ORDER BY hour_band;

-- Question 6: Contribution Margin per Order — Night vs Day
-- What is the contribution margin per delivered order during night and day hours since launch?

-- This calculation includes:
- -- Net revenue = 22% × (GMV − discount) + delivery fee
- -- Rider cost based on order hour
-- Packaging cost = ₹7 per order
-- Night store cost = ₹2,300 per night for every night-enabled store, including nights with zero orders
DESCRIBE stores;

WITH RECURSIVE calendar AS (
    SELECT DATE('2026-09-28') AS order_date

    UNION ALL

    SELECT DATE_ADD(order_date, INTERVAL 1 DAY)
    FROM calendar
    WHERE order_date < (
        SELECT MAX(DATE(created_at_ist))
        FROM orders
        WHERE is_since_launch = 1
    )
),

night_store_cost AS (
    SELECT
        COUNT(*) * 2300 AS total_night_store_cost
    FROM calendar
    CROSS JOIN stores
    WHERE stores.night_enabled = 1
),

order_margin AS (
    SELECT
        o.hour_band,
        o.order_id,
        (
            0.22 * (o.gmv - o.discount)
            + o.delivery_fee
            - c.rider_cost_per_order
            - 7
        ) AS margin_before_store_cost
    FROM orders o
    JOIN cost_rider_by_hour c
        ON o.order_hour = c.hour
    WHERE o.is_since_launch = 1
      AND o.status = 'DELIVERED'
),

margin_summary AS (
    SELECT
        hour_band,
        COUNT(*) AS delivered_orders,
        SUM(margin_before_store_cost) AS margin_before_store_cost
    FROM order_margin
    GROUP BY hour_band
)

SELECT
    m.hour_band,
    m.delivered_orders,
    ROUND(
        (
            m.margin_before_store_cost
            - CASE
                WHEN m.hour_band = 'Night'
                THEN n.total_night_store_cost
                ELSE 0
              END
        ) / m.delivered_orders,
        2
    ) AS contribution_margin_per_order
FROM margin_summary m
CROSS JOIN night_store_cost n
ORDER BY m.hour_band;

-- Question 7: Which City Has the Most Negative Night Contribution Margin per Order?
WITH RECURSIVE calendar AS (
    SELECT DATE('2026-09-28') AS order_date

    UNION ALL

    SELECT DATE_ADD(order_date, INTERVAL 1 DAY)
    FROM calendar
    WHERE order_date < (
        SELECT MAX(DATE(created_at_ist))
        FROM orders
        WHERE is_since_launch = 1
    )
),

city_store_cost AS (
    SELECT
        s.city,
        COUNT(*) * 2300 AS total_night_store_cost
    FROM calendar c
    CROSS JOIN stores s
    WHERE s.night_enabled = 1
    GROUP BY s.city
),

city_order_margin AS (
    SELECT
        o.city,
        COUNT(*) AS night_delivered_orders,
        SUM(
            0.22 * (o.gmv - o.discount)
            + o.delivery_fee
            - r.rider_cost_per_order
            - 7
        ) AS margin_before_store_cost
    FROM orders o
    JOIN cost_rider_by_hour r
        ON o.order_hour = r.hour
    WHERE o.is_since_launch = 1
      AND o.status = 'DELIVERED'
      AND o.hour_band = 'Night'
    GROUP BY o.city
)

SELECT
    m.city,
    m.night_delivered_orders,
    ROUND(
        (
            m.margin_before_store_cost
            - COALESCE(s.total_night_store_cost, 0)
        ) / m.night_delivered_orders,
        2
    ) AS contribution_margin_per_night_order
FROM city_order_margin m
LEFT JOIN city_store_cost s
    ON m.city = s.city
ORDER BY contribution_margin_per_night_order ASC;

-- Question 8: Night Repeat Rate
-- Among customers who placed at least one delivered night order since launch, what percentage placed 
-- two or more delivered night orders?
WITH customer_night_orders AS (
    SELECT
        customer_id,
        COUNT(*) AS night_orders
    FROM orders
    WHERE is_since_launch = 1
      AND status = 'DELIVERED'
      AND hour_band = 'Night'
    GROUP BY customer_id
)

SELECT
    COUNT(*) AS customers_with_night_orders,
    SUM(
        CASE
            WHEN night_orders >= 2 THEN 1
            ELSE 0
        END
    ) AS repeat_night_customers,
    ROUND(
        100.0 * SUM(
            CASE
                WHEN night_orders >= 2 THEN 1
                ELSE 0
            END
        ) / COUNT(*),
        2
    ) AS night_repeat_rate_pct
FROM customer_night_orders;

-- Question 9: Refund Rate — Night vs Day
-- What percentage of delivered GMV was refunded during night and day hours since launch?
-- For this calculation, we'll use:
-- Refund rate = Absolute refunded GMV ÷ Delivered GMV × 100
SELECT
    hour_band,
    ROUND(
        SUM(
            CASE
                WHEN status = 'DELIVERED' THEN gmv
                ELSE 0
            END
        ),
        2
    ) AS delivered_gmv,
    ROUND(
        ABS(SUM(
            CASE
                WHEN status = 'REFUNDED' THEN gmv
                ELSE 0
            END
        )),
        2
    ) AS refunded_gmv,
    ROUND(
        100.0 * ABS(SUM(
            CASE
                WHEN status = 'REFUNDED' THEN gmv
                ELSE 0
            END
        )) /
        NULLIF(SUM(
            CASE
                WHEN status = 'DELIVERED' THEN gmv
                ELSE 0
            END
        ), 0),
        2
    ) AS refund_rate_pct
FROM orders
WHERE is_since_launch = 1
GROUP BY hour_band
ORDER BY hour_band;

-- Question 12: Experiment Analysis — Free Delivery vs Control
-- How many delivered night orders per assigned user did the free-delivery
-- group and control group generate, and what was the percentage lift?
SELECT
    e.experiment_group,
    COUNT(DISTINCT e.customer_id) AS assigned_users,
    COUNT(o.order_id) AS night_delivered_orders,
    ROUND(
        COUNT(o.order_id) * 1.0 /
        COUNT(DISTINCT e.customer_id),
        4
    ) AS night_orders_per_user
FROM experiment_assignment e
LEFT JOIN orders o
    ON e.customer_id = o.customer_id
    AND o.is_since_launch = 1
    AND o.status = 'DELIVERED'
    AND o.hour_band = 'Night'
GROUP BY e.experiment_group
ORDER BY e.experiment_group;

-- M4 – Step 1: Create Customer-Level Experiment Dataset

SELECT
    e.customer_id,
    e.experiment_group,

    COUNT(o.order_id) AS night_delivered_orders,

    CASE
        WHEN COUNT(o.order_id) >= 1 THEN 1
        ELSE 0
    END AS converted,

    ROUND(COALESCE(SUM(o.gmv), 0), 2) AS night_delivered_gmv,

    ROUND(
        SUM(o.gmv) / NULLIF(COUNT(o.order_id), 0),
        2
    ) AS night_aov

FROM experiment_assignment e

LEFT JOIN orders o
    ON e.customer_id = o.customer_id
    AND o.is_since_launch = 1
    AND o.status = 'DELIVERED'
    AND o.hour_band = 'Night'

GROUP BY
    e.customer_id,
    e.experiment_group

ORDER BY e.customer_id;


SELECT
    e.experiment_group,
    COUNT(DISTINCT e.customer_id) AS assigned_users,
    COUNT(o.order_id) AS night_delivered_orders,
    COUNT(DISTINCT CASE
        WHEN o.order_id IS NOT NULL THEN e.customer_id
    END) AS converted_customers
FROM experiment_assignment e
LEFT JOIN orders o
    ON e.customer_id = o.customer_id
    AND o.is_since_launch = 1
    AND o.status = 'DELIVERED'
    AND o.hour_band = 'Night'
GROUP BY e.experiment_group;

-- M4 – Step 11: SQL query
-- First, calculate the variable contribution margin for delivered night orders in each experiment group
SELECT
    e.experiment_group,
    COUNT(o.order_id) AS total_night_orders,

    ROUND(SUM(
        (0.22 * (o.gmv - o.discount))
        + o.delivery_fee
        - c.rider_cost_per_order
        - 7
    ), 2) AS margin_before_store_cost,

    ROUND(
        SUM(
            (0.22 * (o.gmv - o.discount))
            + o.delivery_fee
            - c.rider_cost_per_order
            - 7
        ) / COUNT(o.order_id),
        2
    ) AS margin_per_order_before_store_cost

FROM experiment_assignment e

JOIN orders o
    ON e.customer_id = o.customer_id

JOIN cost_rider_by_hour c
    ON o.order_hour = c.hour

WHERE o.is_since_launch = 1
    AND o.status = 'DELIVERED'
    AND o.hour_band = 'Night'

GROUP BY e.experiment_group;

-- Step 12: Calculate night-store cost
SELECT
    COUNT(*) AS total_store_nights,
    COUNT(*) * 2300 AS total_night_store_cost
FROM (
    SELECT
        s.store_id,
        d.night_date
    FROM stores s
    CROSS JOIN (
        SELECT DISTINCT order_date AS night_date
        FROM orders
        WHERE is_since_launch = 1
    ) d
    WHERE s.night_enabled = 1
) AS store_nights;

-- M4 – Step 12: Correct store-night cost calculation
WITH RECURSIVE calendar AS (
    SELECT DATE('2026-09-28') AS night_date

    UNION ALL

    SELECT DATE_ADD(night_date, INTERVAL 1 DAY)
    FROM calendar
    WHERE night_date < (
        SELECT MAX(order_date)
        FROM orders
        WHERE is_since_launch = 1
    )
)

SELECT
    COUNT(*) AS total_store_nights,
    COUNT(*) * 2300 AS total_night_store_cost
FROM calendar
CROSS JOIN stores
WHERE stores.night_enabled = 1;

-- M4 – Step 13: Allocate store cost between experiment groups
WITH group_orders AS (
    SELECT
        e.experiment_group,
        COUNT(o.order_id) AS total_orders,
        SUM(
            (0.22 * (o.gmv - o.discount))
            + o.delivery_fee
            - c.rider_cost_per_order
            - 7
        ) AS variable_margin
    FROM experiment_assignment e
    JOIN orders o
        ON e.customer_id = o.customer_id
    JOIN cost_rider_by_hour c
        ON o.order_hour = c.hour
    WHERE o.is_since_launch = 1
      AND o.status = 'DELIVERED'
      AND o.hour_band = 'Night'
    GROUP BY e.experiment_group
),
store_cost AS (
    SELECT 2097600 AS total_store_cost
),
total_orders AS (
    SELECT SUM(total_orders) AS all_orders
    FROM group_orders
)
SELECT
    g.experiment_group,
    g.total_orders,
    ROUND(g.variable_margin, 2) AS variable_margin,

    ROUND(
        s.total_store_cost * g.total_orders / t.all_orders,
        2
    ) AS allocated_store_cost,

    ROUND(
        g.variable_margin -
        (s.total_store_cost * g.total_orders / t.all_orders),
        2
    ) AS final_contribution_margin,

    ROUND(
        (
            g.variable_margin -
            (s.total_store_cost * g.total_orders / t.all_orders)
        ) / g.total_orders,
        2
    ) AS margin_per_order

FROM group_orders g
CROSS JOIN store_cost s
CROSS JOIN total_orders t;

-- Step 14: Weekly trend (novelty effect)
SELECT
    o.order_week,
    e.experiment_group,
    COUNT(o.order_id) AS total_night_orders,
    COUNT(DISTINCT e.customer_id) AS customers_with_orders,
    ROUND(
        COUNT(o.order_id) /
        COUNT(DISTINCT e.customer_id),
        4
    ) AS orders_per_ordering_customer
FROM experiment_assignment e
JOIN orders o
    ON e.customer_id = o.customer_id
WHERE o.is_since_launch = 1
  AND o.status = 'DELIVERED'
  AND o.hour_band = 'Night'
GROUP BY
    o.order_week,
    e.experiment_group
ORDER BY
    o.order_week,
    e.experiment_group;
SELECT
    o.order_week,
    e.experiment_group,

    COUNT(o.order_id) AS total_night_orders,

    COUNT(DISTINCT e.customer_id) AS assigned_users,

    ROUND(
        COUNT(o.order_id) /
        COUNT(DISTINCT e.customer_id),
        4
    ) AS orders_per_assigned_user

FROM experiment_assignment e

LEFT JOIN orders o
    ON e.customer_id = o.customer_id
    AND o.is_since_launch = 1
    AND o.status = 'DELIVERED'
    AND o.hour_band = 'Night'

WHERE o.order_week IS NOT NULL

GROUP BY
    o.order_week,
    e.experiment_group

ORDER BY
    o.order_week,
    e.experiment_group;

SELECT VERSION();

-- M4 – Step 14: Correct weekly experiment comparison
WITH RECURSIVE weeks AS (
    SELECT
        DATE('2026-09-28') AS week_start,
        DATE('2026-10-04') AS week_end

    UNION ALL

    SELECT
        DATE_ADD(week_start, INTERVAL 7 DAY),
        DATE_ADD(week_end, INTERVAL 7 DAY)
    FROM weeks
    WHERE week_start < '2026-11-16'
),

weekly_orders AS (
    SELECT
        w.week_start,
        e.experiment_group,
        COUNT(o.order_id) AS total_night_orders
    FROM weeks w
    CROSS JOIN experiment_assignment e
    LEFT JOIN orders o
        ON e.customer_id = o.customer_id
        AND o.created_at_ist >= w.week_start
        AND o.created_at_ist < DATE_ADD(w.week_end, INTERVAL 1 DAY)
        AND o.is_since_launch = 1
        AND o.status = 'DELIVERED'
        AND o.hour_band = 'Night'
    GROUP BY
        w.week_start,
        e.experiment_group
)

SELECT
    week_start,
    DATE_ADD(week_start, INTERVAL 6 DAY) AS week_end,
    experiment_group,
    total_night_orders,
    CASE
        WHEN experiment_group = 'control' THEN 20902
        WHEN experiment_group = 'free_delivery' THEN 21098
    END AS assigned_users,
    ROUND(
        total_night_orders /
        CASE
            WHEN experiment_group = 'control' THEN 20902
            WHEN experiment_group = 'free_delivery' THEN 21098
        END,
        4
    ) AS orders_per_assigned_user
FROM weekly_orders
ORDER BY week_start, experiment_group;
