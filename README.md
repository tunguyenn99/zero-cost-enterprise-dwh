# Kho dữ liệu bán lẻ chạy cục bộ

Lab tạo giao dịch thương mại điện tử bằng Faker, đồng bộ về Apache Doris và tính doanh thu theo ngày, ngành hàng. Dữ liệu mẫu ban đầu gồm 200 khách hàng, 100 sản phẩm, 1.000 đơn trong 180 ngày. Tồn kho thay đổi độc lập với đơn hàng.

[15 ảnh chụp trực tiếp từ các giao diện](docs/screenshots/README.md) · [Bảo mật và vận hành](SECURITY.md)

```mermaid
flowchart LR
    PG[(PostgreSQL)] --> F[Flink CDC] --> B
    PG --> K[Debezium + Kafka] --> B
    M[(MySQL)] --> S[Airflow + Spark] --> B
    subgraph Doris
      B[Bronze] -->|dbt| V[Silver] -->|dbt| G[Gold]
    end
    B -->|Spark| I[Iceberg on MinIO]
    N[Nessie] --- I
    G --> BI[Superset / Power BI]
```

## Chạy lần đầu

Dùng Linux x86-64, Docker Compose v2.24+, Python 3.12, uv, GNU Make và curl. Lần đầu cần Internet để tải image, thư viện và JAR. Máy 8 GB nên chạy từng nhóm dịch vụ. Các lệnh bên dưới chạy từ thư mục gốc.

```sh
make demo
make permissions
make check
make status
```

`make demo` tạo `.env` và khóa cục bộ, khởi động nguồn và Faker, tạo kho, nạp snapshot hai bảng rồi chạy dbt. Lệnh này **thay dữ liệu Bronze** khi chạy lại. Nó kiểm tra hai bảng tạm trước khi thay từng bảng. Việc thay hai bảng không phải một giao dịch chung. Dừng CDC và Airflow trước khi nạp lại. Nếu chỉ muốn xem dữ liệu hiện tại, dùng `make check`.

Doris lưu đơn theo khóa order_id, sản phẩm theo product_id. View silver.order_details ghép hai bảng. gold.daily_sales cộng doanh thu VND của các đơn paid theo ngày đặt. Lệnh kiểm tra đối chiếu số đơn và doanh thu với Bronze.

## Cấu hình

| Nơi lưu | Nội dung | Cách tạo |
|---|---|---|
| `.env` | Cổng trên máy và image MinIO, không có mật khẩu | `make env` sao chép từ [.env.example](.env.example) |
| `.local/secrets/` | Mật khẩu và khóa, mỗi tài khoản một file | `make secrets` tạo ngẫu nhiên |

Cả hai đều bị Git bỏ qua. Sửa `.env` khi trùng cổng, rồi chạy lại lệnh `make` của dịch vụ đó. Mật khẩu không đặt trong `.env` vì biến môi trường hiện ra khi chạy `docker inspect`. Compose mount từng file vào `/run/secrets` của đúng service cần dùng.

## Chạy từng luồng

Sau demo, chọn một luồng CDC tại một thời điểm. Flink chạy SQL Client local chung network namespace với Doris do backend quảng bá địa chỉ loopback.

```sh
make flink
make cdc-test
make stop-cdc

make kafka
make cdc-test
make stop-cdc
```

Chờ connector khởi động trước khi kiểm thử. Test tạo một đơn có ID âm, chờ Doris nhận trạng thái paid, đổi thành cancelled rồi xóa và kiểm tra. Mỗi connector giữ một replication slot riêng. Nếu bỏ lỡ sự kiện xóa trong lúc chuyển luồng, dừng các luồng rồi nạp lại snapshot.

| Lệnh | Chức năng |
|---|---|
| `make sources` | Bật PostgreSQL, MySQL và Faker |
| `make warehouse` | Khởi tạo schema, bảng và phân quyền Doris |
| `make models` | Chạy dbt build |
| `make docs` | Tạo dbt Docs trong dbt/target |
| `make cold` | Bật MinIO, tạo bucket archive, cấp quyền cho Spark và bật Nessie |
| `make batch` | Kiểm tra checksum JAR, chạy Airflow và Spark local |
| `make bi` | Bật Superset và cấu hình kết nối chỉ đọc |
| `make dashboard` | Tạo dashboard lần đầu trong Superset |
| `make adminer` | Bật giao diện quản lý hai nguồn |
| `make stop` | Dừng riêng lab, giữ volume |

DAG products_hourly đọc MySQL qua JDBC mỗi giờ, upsert sản phẩm vào Bronze. Bật cold storage trước khi trigger archive_orders trong Airflow. DAG này ghi thay thế bảng lake.shop.orders bằng các đơn trên 90 ngày và đọc lại để kiểm tra số dòng. Bản thử giữ dữ liệu nóng, chưa dọn snapshot cũ. Nếu registry không còn cung cấp image MinIO, khai báo MINIO_IMAGE và MC_IMAGE trong `.env` bằng image tương thích mà bạn có quyền sử dụng.

## Kết nối

Bảng dưới dùng cổng mặc định trong `.env.example`. Mật khẩu nằm trong từng file thuộc `.local/secrets/`. Chỉ xem trên máy cá nhân. PostgreSQL và MySQL trong Adminer dùng tên host nội bộ pg và mysql.

| Dịch vụ | Địa chỉ trên máy | Tài khoản và file mật khẩu |
|---|---|---|
| PostgreSQL shop | 127.0.0.1 cổng 15432 | shop_writer / pg_writer |
| MySQL erp | 127.0.0.1 cổng 13306 | shop_reader / mysql_reader |
| [Doris](http://localhost:18030) | MySQL protocol cổng 19030 | shop_bi / doris_bi |
| [Airflow](http://localhost:18080) | 18080 | admin, file standalone_admin_password.txt bên trong /opt/airflow |
| [Superset](http://localhost:18088) | 18088 | admin / superset_admin |
| [MinIO](http://localhost:19001) | 19001 | storageadmin / minio_root |
| [Nessie](http://localhost:19120) | 19120 | Không xác thực, có quyền ghi catalog |
| [Adminer](http://localhost:18081) | 18081 | Tài khoản nguồn |
| [Kafka UI](http://localhost:18082) | 18082 | Chỉ đọc, không xác thực |

Để xem mật khẩu Airflow tại máy lab, dùng `docker compose exec airflow cat /opt/airflow/standalone_admin_password.txt`. Với Power BI Desktop, dùng MySQL Connector/NET và [Power Query](bi/sales.pq) cùng tài khoản shop_bi. Phần này chưa được kiểm thử trên Windows.

## Phát triển

| Đường dẫn | Trách nhiệm |
|---|---|
| dwh/ | Kết nối, tạo giao dịch, Kafka consumer, nạp snapshot và đối chiếu |
| infra/ | Script khởi tạo của từng dịch vụ, image Airflow và danh sách checksum JAR |
| flink/ | SQL CDC và image có kiểm tra checksum connector |
| dags/ | DAG Airflow và job Spark |
| dbt/ | Nguồn và mô hình theo tầng bronze, silver, gold, cùng macro và kiểm thử SQL |
| bi/ | Dashboard Superset và Power Query |
| tests/ | unit/ chạy độc lập, integration/ cần lab đang chạy (phân quyền và CDC) |
| tools/ | Tạo thông tin đăng nhập cho lab |
| docs/screenshots/ | Ảnh UI chụp tại từng giai đoạn |

```sh
make setup
make ci
# Sau khi kho và nguồn đã chạy
make permissions
```

CI kiểm tra Ruff, pytest, Docker Compose và dbt parse. Kiểm thử phân quyền cần database đang chạy. Dùng `uv lock` khi thay dependency, review và commit cả pyproject.toml lẫn uv.lock.
