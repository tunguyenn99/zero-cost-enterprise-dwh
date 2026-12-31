{{ config(materialized='view', schema='gold') }}
with activity as (
    select distinct customer_id, date_trunc(order_day, 'month') as order_month
    from {{ ref('order_details') }}
    where status = 'paid'
), cohorts as (
    select customer_id, min(order_month) as cohort_month from activity group by customer_id
), counted as (
    select c.cohort_month, months_diff(a.order_month, c.cohort_month) as months_since,
           count(*) as active_customers
    from activity a join cohorts c on a.customer_id = c.customer_id
    group by c.cohort_month, months_diff(a.order_month, c.cohort_month)
)
select cohort_month, date_format(cohort_month, '%Y-%m') as cohort, months_since,
       concat('+', months_since, ' tháng') as period, active_customers,
       first_value(active_customers) over (partition by cohort_month order by months_since) as cohort_size,
       active_customers / first_value(active_customers) over (partition by cohort_month order by months_since) as retention
from counted
