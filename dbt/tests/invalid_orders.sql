select * from {{ ref('order_details') }}
where category is null or amount is null or qty is null or status is null or qty <= 0 or amount <= 0 or status not in ('paid','pending','cancelled')
