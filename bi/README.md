# Reports

[Tiếng Việt](#báo-cáo)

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

# Báo cáo

| File | Chức năng |
|---|---|
| `dashboard.py` | Tạo dashboard "Phân tích bán hàng" trong Superset qua API |
| `sales.pq` | Nguồn Power Query cho Power BI Desktop, đọc `gold.daily_sales` |

Chạy `make bi`, sau đó `make dashboard`. Script nhận diện biểu đồ theo tên, nên chạy lại sẽ cập nhật và ghi đè chỉnh sửa tay. Muốn giữ bản riêng, hãy lưu dashboard với tên khác.

| Tab | Nên xem gì |
|---|---|
| Tổng quan | Đỉnh ngày sale, hiệu ứng cuối tuần, ngành hàng bị hủy nhiều nhất, tăng trưởng theo tháng. Bộ lọc: thời gian, ngành hàng, thành phố |
| Sản phẩm | Doanh thu tập trung tới đâu, khoảng giá, sản phẩm bán chạy sẽ hết trong 14 ngày |
| Khách hàng | Nhóm nào mang lại doanh thu, bao nhiêu khách quay lại, khách giá trị cao sắp rời bỏ |

Ba bộ lọc chỉ áp dụng cho tab Tổng quan, vì các mart còn lại là số tổng của cả giai đoạn. Superset kết nối bằng `shop_bi`, chỉ đọc được Gold. Dataset là câu `SELECT` vì tài khoản này không được xem định nghĩa view.
