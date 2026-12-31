# Service setup

[Tiếng Việt](#khởi-tạo-dịch-vụ)

One folder per service. `compose.yaml` mounts these scripts into the containers.

| Path | Purpose | When it runs |
|---|---|---|
| `postgres/init.sh` | Tables, accounts and publications for CDC | First start with an empty volume |
| `mysql/init.sh` | Product table, writer and reader accounts | First start with an empty volume |
| `doris/start.sh` | Sets root and admin passwords, then starts Doris | Every start, passwords once |
| `minio/setup.sh` | Archive bucket and a limited account for Spark | `make cold` |
| `superset/start.sh` | Metadata, admin user and the read-only Doris connection | Every start |
| `airflow/` | Airflow image with Java, Spark and dbt, plus JAR download and checksums | `make batch` |
| `postgres/monitor.sh` | Read-only account for monitoring, safe to repeat | `make monitoring` |
| `prometheus/` | Scrape targets and alert rules | `make monitoring` |
| `grafana/` | Data source and the operations dashboard | `make monitoring` |
| `openmetadata/start.sh` | Loads credentials, migrates the database, starts the server | `make openmetadata` |

| Alert | Fires when |
|---|---|
| LayerUnavailable | A database has not answered for 2 minutes |
| BronzeBehindSource | Bronze differs from PostgreSQL by more than 100 orders for 10 minutes |
| GoldRevenueMismatch | Gold and Bronze revenue differ for 10 minutes |
| ReplicationSlotNearLimit | A slot holds more than 384 MB of the 512 MB limit |
| KafkaConsumerLag | The consumer is more than 1,000 events behind for 5 minutes |

Alerts appear in Prometheus and Grafana. Nothing sends email or chat messages. BronzeBehindSource also fires when no CDC path is running and the source keeps changing.

Changing an init script does not affect databases that already exist.

# Khởi tạo dịch vụ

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
