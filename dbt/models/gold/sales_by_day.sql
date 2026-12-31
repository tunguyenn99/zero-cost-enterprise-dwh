{{ config(materialized='view', schema='gold') }}
select order_day,
       date_trunc(order_day, 'month') as order_month,
       date_format(order_day, '%Y-%m') as month_label,
       case dayofweek(order_day) when 1 then 'CN' else concat('T', dayofweek(order_day)) end as weekday,
       category, city,
       count(*) as orders,
       sum(if(status = 'paid', 1, 0)) as paid_orders,
       sum(if(status = 'cancelled', 1, 0)) as cancelled_orders,
       sum(if(status = 'paid', qty, 0)) as units,
       sum(if(status = 'paid', amount, 0)) as revenue_vnd,
       sum(if(status = 'cancelled', amount, 0)) as cancelled_vnd,
       -- The current day is still receiving orders. Trends should leave it out.
       if(order_day < current_date(), 1, 0) as is_complete
from {{ ref('order_details') }}
group by 1, 2, 3, 4, 5, 6, 13
