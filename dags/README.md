# Airflow DAGs

[Tiếng Việt](#dag-airflow)

`shop.py` runs Spark locally inside the Airflow container. `transform.py` runs dbt.

| DAG | Schedule | What it does |
|---|---|---|
| `products_hourly` | every hour | Reads MySQL products over JDBC, upserts them into `bronze.products` |
| `dbt_build` | after each `products_hourly` load | Rebuilds the dbt models and runs every data test |
| `archive_orders` | manual | Writes orders older than 90 days to the Iceberg table `lake.shop.orders`, then checks the row count |

Start with `make batch`. Run `make cold` before triggering `archive_orders`. Spark tasks retry twice, one minute apart. dbt lives in its own virtual environment because its packages conflict with Airflow's. The image and JAR list are in [infra/airflow](../infra/README.md).

# DAG Airflow

`shop.py` chạy Spark local bên trong container Airflow. `transform.py` chạy dbt.

| DAG | Lịch chạy | Chức năng |
|---|---|---|
| `products_hourly` | mỗi giờ | Đọc sản phẩm từ MySQL qua JDBC, upsert vào `bronze.products` |
| `dbt_build` | sau mỗi lần `products_hourly` nạp xong | Tạo lại mô hình dbt và chạy toàn bộ kiểm thử dữ liệu |
| `archive_orders` | thủ công | Ghi đơn trên 90 ngày vào bảng Iceberg `lake.shop.orders`, rồi kiểm tra số dòng |

Khởi động bằng `make batch`. Chạy `make cold` trước khi trigger `archive_orders`. Task Spark thử lại hai lần, cách nhau một phút. dbt nằm trong môi trường ảo riêng vì thư viện của nó xung đột với Airflow. Image và danh sách JAR nằm ở [infra/airflow](../infra/README.md).
