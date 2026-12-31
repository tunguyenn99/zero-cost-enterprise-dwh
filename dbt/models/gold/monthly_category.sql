{{ config(materialized='view', schema='gold') }}
with monthly as (
    select order_month, category, sum(revenue_vnd) as revenue_vnd,
           sum(paid_orders) as paid_orders, count(distinct order_day) as active_days
    from {{ ref('sales_by_day') }}
    group by order_month, category
), compared as (
    select *, sum(revenue_vnd) over (partition by order_month) as month_revenue_vnd,
           lag(revenue_vnd / active_days) over (partition by category order by order_month) as previous_daily_vnd
    from monthly
)
select order_month, date_format(order_month, '%Y-%m') as month_label, category, paid_orders, revenue_vnd, active_days,
       revenue_vnd / nullif(month_revenue_vnd, 0) as revenue_share,
       -- Daily averages keep partial first and last months comparable.
       (revenue_vnd / active_days) / nullif(previous_daily_vnd, 0) - 1 as daily_growth
from compared
