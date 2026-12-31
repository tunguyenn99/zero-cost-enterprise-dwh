# Báo cáo

[English](README.md) · **Tiếng Việt**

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
