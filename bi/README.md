# Reports

**English** · [Tiếng Việt](README.vi.md)

| File | Purpose |
|---|---|
| `dashboard.py` | Builds the "Phân tích bán hàng" dashboard in Superset through its API |
| `sales.pq` | Power Query source for Power BI Desktop, reads `gold.daily_sales` |

Run `make bi`, then `make dashboard`. The script matches charts by name, so running it again updates them and overwrites manual edits. To keep your own changes, save the dashboard under another name.

| Tab | What to look for |
|---|---|
| Tổng quan (Overview) | Sale-day peaks, weekend effect, which category cancels most, month-on-month growth. Filters: time, category, city |
| Sản phẩm (Products) | How concentrated revenue is, price bands, best sellers that run out within 14 days |
| Khách hàng (Customers) | Who brings the revenue, how many buyers return, valuable customers about to leave |

The three filters apply only to the Overview tab. The other marts are totals over the whole period. Superset connects as `shop_bi`, which can only read Gold. Datasets are `SELECT` queries because that account may not inspect view definitions.
