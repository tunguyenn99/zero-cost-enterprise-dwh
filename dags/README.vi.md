# DAG Airflow

[English](README.md) · **Tiếng Việt**

`shop.py` chạy Spark local bên trong container Airflow. `transform.py` chạy dbt.

| DAG | Lịch chạy | Chức năng |
|---|---|---|
| `products_hourly` | mỗi giờ | Đọc sản phẩm từ MySQL qua JDBC, upsert vào `bronze.products` |
| `dbt_build` | sau mỗi lần `products_hourly` nạp xong | Tạo lại mô hình dbt và chạy toàn bộ kiểm thử dữ liệu |
| `archive_orders` | thủ công | Ghi đơn trên 90 ngày vào bảng Iceberg `lake.shop.orders`, rồi kiểm tra số dòng |

Khởi động bằng `make batch`. Chạy `make cold` trước khi trigger `archive_orders`. Task Spark thử lại hai lần, cách nhau một phút. dbt nằm trong môi trường ảo riêng vì thư viện của nó xung đột với Airflow. Image và danh sách JAR nằm ở [infra/airflow](../infra/README.vi.md).
