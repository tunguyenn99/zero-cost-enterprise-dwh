# Gói Python

[English](README.md) · **Tiếng Việt**

Toàn bộ mã kết nối trực tiếp tới database. Gói chạy trên máy (`LOCAL=1`, do Makefile đặt) và trong container generator, sink.

| File | Chức năng | Lệnh |
|---|---|---|
| `connections.py` | Mở kết nối, mỗi vai trò một tài khoản. Đọc mật khẩu từ `.local/secrets` hoặc `/run/secrets` | được import |
| `generator.py` | Tạo 2.000 khách, 100 sản phẩm và 180 ngày đơn hàng, sau đó thay đổi dữ liệu mỗi giây | `make sources` |
| `warehouse.py` | Tạo bảng Bronze, tài khoản và quyền. Với `--snapshot`, nạp lại cả ba bảng | `make warehouse`, `make demo` |
| `consumer.py` | Đăng ký connector Debezium và ghi sự kiện Kafka vào Doris | `make kafka` |
| `metrics.py` | Cung cấp số tổng của nguồn và kho cho Prometheus | `make monitoring` |
| `verify.py` | Đối chiếu tổng của Gold với Bronze | `make check` |

Lịch sử mô phỏng chỉ được ghi một lần, khi nguồn có ít hơn 2.000 khách. Mức tăng trưởng, ngày sale, nhu cầu theo ngành hàng và tỷ lệ hủy nằm ở đầu file `generator.py`.
