# Python package

[Tiếng Việt](#gói-python)

Everything that talks to the databases directly. It runs both on the host (`LOCAL=1`, set by the Makefile) and inside the generator and sink containers.

| File | Purpose | Run with |
|---|---|---|
| `connections.py` | Opens connections with one account per role. Reads passwords from `.local/secrets` or `/run/secrets` | imported |
| `generator.py` | Creates 2,000 customers, 100 products and 180 days of orders, then changes data every second | `make sources` |
| `warehouse.py` | Creates Bronze tables, users and grants. With `--snapshot`, reloads all three tables | `make warehouse`, `make demo` |
| `consumer.py` | Registers the Debezium connector and applies Kafka events to Doris | `make kafka` |
| `metrics.py` | Serves source and warehouse totals to Prometheus | `make monitoring` |
| `verify.py` | Compares Gold totals with Bronze | `make check` |

The simulated history is written once, when the source has fewer than 2,000 customers. Growth, sale days, category demand and cancel rates are constants at the top of `generator.py`.

# Gói Python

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
