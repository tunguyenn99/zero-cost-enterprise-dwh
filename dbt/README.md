# dbt project

**English** · [Tiếng Việt](README.vi.md)

Turns Bronze into analysis-ready tables. All models are views, so they always reflect the latest Bronze data.

```
bronze.customers ─► silver.customers ─┐
bronze.products ──► silver.products ──┼─► silver.order_details ─► gold.*
bronze.orders ────────────────────────┘
```

| Gold model | One row per | Key columns |
|---|---|---|
| `daily_sales` | day, category | paid_orders, units, revenue_vnd |
| `sales_by_day` | day, category, city | orders, cancelled_orders, weekday, is_complete |
| `monthly_category` | month, category | revenue_share, daily_growth |
| `product_performance` | product | abc_class, cumulative_share, days_of_cover |
| `customer_segments` | customer with a paid order | r_score, f_score, m_score, segment |
| `cohort_retention` | first-purchase month, months since | cohort_size, retention |

How the less obvious numbers work:

- **daily_growth** compares average revenue per day, so a partial month stays comparable.
- **abc_class**: A products make the first 80% of revenue, B the next 15%, C the rest.
- **days_of_cover** is current stock divided by average daily sales over the last 30 full days. Stock in this lab changes at random.
- **segment** uses quintiles of recency and frequency. Customers whose first order is within 30 days are always "Khách mới" (new).
- **is_complete** is 0 for today, which is still receiving orders.

Tests in `tests/` check order validity, retention bounds, and that five marts add up to the same revenue as Silver. Run `make models` to build and test, `make docs` for lineage. The `schema` macro uses the layer name as the database name.
