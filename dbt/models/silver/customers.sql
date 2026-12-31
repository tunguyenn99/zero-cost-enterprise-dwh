{{ config(materialized='view') }}
-- The source spells one city in several ways: "TP. Huế", "Thành phố Huế", "thành phố Huế".
select customer_id,
       coalesce(nullif(trim(regexp_replace(city, '^(TP[.]|[Tt]hành phố) *', '')), ''), 'Không rõ') as city
from {{ source('bronze', 'customers') }}
