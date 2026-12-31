{{ config(materialized='view') }}
select product_id, product_name, category, price, stock,
       case when price < 100000 then '1. Dưới 100k'
            when price < 300000 then '2. 100k-300k'
            when price < 600000 then '3. 300k-600k'
            else '4. Từ 600k' end as price_band
from {{ source('bronze', 'products') }}
