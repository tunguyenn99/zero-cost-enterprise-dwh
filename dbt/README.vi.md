# Dự án dbt

[English](README.md) · **Tiếng Việt**

Biến Bronze thành bảng sẵn sàng để phân tích. Mọi mô hình là view, nên luôn phản ánh dữ liệu Bronze mới nhất.

```
bronze.customers ─► silver.customers ─┐
bronze.products ──► silver.products ──┼─► silver.order_details ─► gold.*
bronze.orders ────────────────────────┘
```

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
