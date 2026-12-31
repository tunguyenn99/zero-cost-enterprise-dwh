{{ config(materialized='view', schema='gold') }}
select order_day, category, count(*) as paid_orders,
       sum(qty) as units, sum(amount) as revenue_vnd
from {{ ref('order_details') }}
where status = 'paid'
group by order_day, category
