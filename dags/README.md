# Airflow DAGs

[Tiếng Việt](#dag-airflow)

`shop.py` defines two DAGs. Both run Spark locally inside the Airflow container.

| DAG | Schedule | What it does |
|---|---|---|
| `products_hourly` | every hour | Reads MySQL products over JDBC, upserts them into `bronze.products` |
| `archive_orders` | manual | Writes orders older than 90 days to the Iceberg table `lake.shop.orders`, then checks the row count |

Start with `make batch`. Run `make cold` before triggering `archive_orders`. Each task retries twice, one minute apart. The image and JAR list are in [infra/airflow](../infra/README.md).

# DAG Airflow

`shop.py` khai báo hai DAG. Cả hai chạy Spark local bên trong container Airflow.

| DAG | Lịch chạy | Chức năng |
|---|---|---|
| `products_hourly` | mỗi giờ | Đọc sản phẩm từ MySQL qua JDBC, upsert vào `bronze.products` |
| `archive_orders` | thủ công | Ghi đơn trên 90 ngày vào bảng Iceberg `lake.shop.orders`, rồi kiểm tra số dòng |

Khởi động bằng `make batch`. Chạy `make cold` trước khi trigger `archive_orders`. Mỗi task thử lại hai lần, cách nhau một phút. Image và danh sách JAR nằm ở [infra/airflow](../infra/README.md).
