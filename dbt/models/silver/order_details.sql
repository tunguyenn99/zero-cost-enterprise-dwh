{{ config(materialized='view') }}
select o.order_id, o.customer_id, o.product_id, o.order_day, o.qty, o.amount,
       lower(trim(o.status)) as status,
       p.category, p.product_name, p.price_band, c.city
from {{ source('bronze','orders') }} o
left join {{ ref('products') }} p on o.product_id = p.product_id
left join {{ ref('customers') }} c on o.customer_id = c.customer_id
