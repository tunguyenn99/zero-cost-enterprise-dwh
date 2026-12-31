{{ config(materialized='view') }}
select o.order_id, o.customer_id, o.order_day, o.qty, o.amount,
       lower(trim(o.status)) as status, p.category, p.product_name
from {{ source('bronze','orders') }} o
left join {{ source('bronze','products') }} p on o.product_id = p.product_id
