-- Every mart must add up to the same paid revenue as Silver.
with expected as (
    select sum(amount) as revenue_vnd from {{ ref('order_details') }} where status = 'paid'
), marts as (
{%- for mart in ['daily_sales', 'sales_by_day', 'monthly_category', 'product_performance', 'customer_segments'] %}
    select '{{ mart }}' as mart, sum(revenue_vnd) as revenue_vnd from {{ ref(mart) }}
    {% if not loop.last %}union all{% endif %}
{%- endfor %}
)
select m.mart, m.revenue_vnd, e.revenue_vnd as expected_vnd
from marts m cross join expected e
where m.revenue_vnd is null or m.revenue_vnd <> e.revenue_vnd
