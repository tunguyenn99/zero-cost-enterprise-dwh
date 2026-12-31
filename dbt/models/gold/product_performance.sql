{{ config(materialized='view', schema='gold') }}
with sales as (
    select product_id,
           sum(if(status = 'paid', amount, 0)) as revenue_vnd,
           sum(if(status = 'paid', qty, 0)) as units,
           sum(if(status = 'paid' and order_day >= date_sub(current_date(), 30)
                  and order_day < current_date(), qty, 0)) as units_30d,
           count(*) as orders,
           sum(if(status = 'cancelled', 1, 0)) as cancelled_orders
    from {{ ref('order_details') }}
    group by product_id
), joined as (
    select p.product_id, p.product_name, p.category, p.price, p.price_band, p.stock,
           coalesce(s.revenue_vnd, 0) as revenue_vnd, coalesce(s.units, 0) as units,
           coalesce(s.units_30d, 0) as units_30d, coalesce(s.orders, 0) as orders,
           coalesce(s.cancelled_orders, 0) as cancelled_orders
    from {{ ref('products') }} p
    left join sales s on p.product_id = s.product_id
), ranked as (
    select *, row_number() over (order by revenue_vnd desc, product_id) as revenue_rank,
           sum(revenue_vnd) over (order by revenue_vnd desc, product_id
               rows between unbounded preceding and current row) as running_vnd,
           sum(revenue_vnd) over () as total_vnd
    from joined
)
select product_id, product_name, category, price, price_band, stock, revenue_vnd, units,
       units_30d, orders, cancelled_orders, revenue_rank,
       running_vnd / nullif(total_vnd, 0) as cumulative_share,
       -- A product belongs to the class in which its own revenue starts.
       case when (running_vnd - revenue_vnd) / nullif(total_vnd, 0) < 0.8 then 'A'
            when (running_vnd - revenue_vnd) / nullif(total_vnd, 0) < 0.95 then 'B'
            else 'C' end as abc_class,
       stock / nullif(units_30d / 30, 0) as days_of_cover
from ranked
