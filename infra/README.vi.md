# Khởi tạo dịch vụ

[English](README.md) · **Tiếng Việt**

Mỗi dịch vụ một thư mục. `compose.yaml` mount các script này vào container.

| Đường dẫn | Chức năng | Chạy khi nào |
|---|---|---|
| `postgres/init.sh` | Bảng, tài khoản và publication cho CDC | Lần đầu, khi volume trống |
| `mysql/init.sh` | Bảng sản phẩm, tài khoản ghi và đọc | Lần đầu, khi volume trống |
| `doris/start.sh` | Đặt mật khẩu root và admin rồi khởi động Doris | Mỗi lần khởi động, mật khẩu chỉ đặt một lần |
| `minio/setup.sh` | Bucket lưu trữ và tài khoản giới hạn cho Spark | `make cold` |
| `superset/start.sh` | Metadata, tài khoản admin và kết nối Doris chỉ đọc | Mỗi lần khởi động |
| `airflow/` | Image Airflow có Java, Spark và dbt, tải JAR và kiểm tra checksum | `make batch` |
| `postgres/monitor.sh` | Tài khoản chỉ đọc cho giám sát, chạy lại được | `make monitoring` |
| `prometheus/` | Danh sách nguồn số liệu và luật cảnh báo | `make monitoring` |
| `grafana/` | Nguồn dữ liệu và dashboard vận hành | `make monitoring` |
| `openmetadata/start.sh` | Đọc khóa, nâng cấp database rồi khởi động máy chủ | `make openmetadata` |

| Cảnh báo | Bật khi |
|---|---|
| LayerUnavailable | Một database không trả lời trong 2 phút |
| BronzeBehindSource | Bronze lệch PostgreSQL hơn 100 đơn trong 10 phút |
| GoldRevenueMismatch | Doanh thu Gold và Bronze lệch nhau trong 10 phút |
| ReplicationSlotNearLimit | Một slot giữ hơn 384 MB trên giới hạn 512 MB |
| KafkaConsumerLag | Consumer chậm hơn 1.000 sự kiện trong 5 phút |

Cảnh báo hiện trong Prometheus và Grafana, chưa gửi email hay tin nhắn. BronzeBehindSource cũng bật khi không có luồng CDC nào chạy mà nguồn vẫn thay đổi.

Sửa script khởi tạo không ảnh hưởng tới database đã tồn tại.
