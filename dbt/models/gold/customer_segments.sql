{{ config(materialized='view', schema='gold') }}
with purchases as (
    select customer_id, max(city) as city, min(order_day) as first_order,
           max(order_day) as last_order, count(*) as paid_orders, sum(amount) as revenue_vnd
    from {{ ref('order_details') }}
    where status = 'paid'
    group by customer_id
), scored as (
    select *, datediff(current_date(), last_order) as recency_days,
           datediff(current_date(), first_order) as age_days,
           ntile(5) over (order by last_order, customer_id) as r_score,
           ntile(5) over (order by paid_orders, customer_id) as f_score,
           ntile(5) over (order by revenue_vnd, customer_id) as m_score
    from purchases
)
select customer_id, city, first_order, last_order, recency_days, paid_orders, revenue_vnd,
       r_score, f_score, m_score,
       case when age_days <= 30 then 'Khách mới'
            when f_score >= 4 and r_score >= 4 then 'Khách tốt nhất'
            when f_score >= 4 and r_score <= 2 then 'Nguy cơ rời bỏ'
            when f_score >= 3 then 'Trung thành'
            when r_score <= 2 then 'Ngủ đông'
            else 'Mua thưa' end as segment
from scored
