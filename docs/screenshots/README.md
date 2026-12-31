# Ảnh giao diện của lab

Ảnh chụp trực tiếp trong Chrome khi chạy từng nhóm dịch vụ. Dữ liệu là giao dịch mẫu từ Faker. Thời điểm chụp khác nhau nên doanh thu, số đơn và trạng thái dịch vụ có thể thay đổi giữa các ảnh.

| Giai đoạn | Mở ảnh | Nội dung |
|---|---|---|
| Nguồn | [PostgreSQL](postgresql.png) · [MySQL](mysql.png) | Adminer kết nối tới shop.orders và erp.products. |
| CDC | [Flink Dashboard](flink.png) · [Checkpoints](flink-checkpoints.png) | Job streaming và các checkpoint của cụm standalone chạy SQL trong flink/orders.sql. Lần chụp này dùng JobManager và TaskManager thay cho chế độ local mặc định. |
| CDC thay thế | [Debezium](debezium.png) · [Kafka](kafka-messages.png) | Kafka UI hiển thị connector orders, task và sự kiện trong shop.public.orders. Hai luồng CDC chạy lần lượt. |
| Batch | [Airflow](airflow.png) · [Spark History Server](spark.png) | Danh sách DAG và job Spark đã hoàn tất khi chạy lại products_hourly. |
| Kho dữ liệu | [Doris Playground](doris.png) | SQL và kết quả truy vấn gold.daily_sales. |
| Biến đổi | [Đồ thị dbt](dbt.png) · [Mô hình Gold](dbt-lineage.png) | dbt Docs đọc manifest và catalog tạo từ dự án. |
| Lưu trữ | [Nessie](nessie.png) · [Parquet](minio-data.png) · [Metadata](minio.png) | Nessie hiển thị lịch sử commit của nhánh main: tạo namespace shop và các lần DAG archive_orders ghi bảng Iceberg shop.orders. MinIO Console hiển thị thư mục data và metadata của bảng. |
| BI | [Superset](superset.png) | Dashboard doanh thu cửa hàng đọc view Gold. |
