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
| `airflow/` | Airflow image with Java and Spark, plus JAR download and checksums | `make batch` |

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
| `airflow/` | Image Airflow có Java và Spark, tải JAR và kiểm tra checksum | `make batch` |

Sửa script khởi tạo không ảnh hưởng tới database đã tồn tại.
