# dbt project

[Tiếng Việt](#dự-án-dbt)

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

# Dự án dbt

Biến Bronze thành bảng sẵn sàng để phân tích. Mọi mô hình là view, nên luôn phản ánh dữ liệu Bronze mới nhất. Sơ đồ phụ thuộc ở phần tiếng Anh phía trên.

| Mô hình Gold | Mỗi dòng là | Cột chính |
|---|---|---|
| `daily_sales` | ngày, ngành hàng | paid_orders, units, revenue_vnd |
| `sales_by_day` | ngày, ngành hàng, thành phố | orders, cancelled_orders, weekday, is_complete |
| `monthly_category` | tháng, ngành hàng | revenue_share, daily_growth |
| `product_performance` | sản phẩm | abc_class, cumulative_share, days_of_cover |
| `customer_segments` | khách có đơn đã thanh toán | r_score, f_score, m_score, segment |
| `cohort_retention` | tháng mua đầu tiên, số tháng sau đó | cohort_size, retention |

Cách tính những số dễ hiểu nhầm:

- **daily_growth** so sánh doanh thu bình quân ngày, nên tháng chưa đủ ngày vẫn so sánh được.
- **abc_class**: nhóm A tạo ra 80% doanh thu đầu tiên, nhóm B 15% tiếp theo, còn lại là C.
- **days_of_cover** là tồn kho hiện tại chia cho lượng bán bình quân ngày trong 30 ngày trọn vẹn gần nhất. Tồn kho trong lab thay đổi ngẫu nhiên.
- **segment** dựa trên ngũ phân vị của độ gần đây và tần suất. Khách có đơn đầu tiên trong 30 ngày luôn thuộc nhóm "Khách mới".
- **is_complete** bằng 0 với ngày hôm nay, vì vẫn đang nhận đơn.

Các test trong `tests/` kiểm tra đơn hợp lệ, giới hạn của tỷ lệ quay lại, và năm mart có cùng tổng doanh thu với Silver. Chạy `make models` để tạo và kiểm thử, `make docs` để xem lineage. Macro `schema` dùng tên tầng làm tên database.
