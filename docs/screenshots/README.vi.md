# Ảnh giao diện

[English](README.md) · **Tiếng Việt**

Ảnh chụp trong Chrome khi chạy từng nhóm dịch vụ. Dữ liệu là mô phỏng. Thời điểm chụp khác nhau nên số tổng có thể khác nhau giữa các ảnh.

| Giai đoạn | Mở ảnh | Nội dung |
|---|---|---|
| Nguồn | [PostgreSQL](postgresql.png) · [MySQL](mysql.png) | Adminer mở shop.orders và erp.products |
| CDC | [Job Flink](flink.png) · [Checkpoints](flink-checkpoints.png) | Job streaming từ flink/orders.sql, lần chụp này dùng JobManager và TaskManager thay cho chế độ local mặc định |
| CDC thay thế | [Debezium](debezium.png) · [Kafka](kafka-messages.png) | Kafka UI với connector orders và sự kiện trong shop.public.orders |
| Batch | [Airflow](airflow.png) · [Spark History Server](spark.png) | Danh sách DAG và job products_hourly đã hoàn tất |
| Kho dữ liệu | [Doris Playground](doris.png) | Truy vấn trên gold.daily_sales |
| Biến đổi | [Lineage](dbt.png) · [Mô hình Gold](dbt-lineage.png) | dbt Docs: toàn bộ lineage và trang customer_segments |
| Lưu trữ | [Nessie](nessie.png) · [Parquet](minio-data.png) · [Metadata](minio.png) | Lịch sử commit của nhánh main và các file của bảng trong MinIO |
| Giám sát | [Grafana](grafana.png) | Độ trễ CDC, độ khớp các tầng và trạng thái thành phần |
| Danh mục | [OpenMetadata](openmetadata.png) | Lineage của silver.order_details |
| BI | [Tổng quan](superset-overview.png) · [Sản phẩm](superset-products.png) · [Khách hàng](superset-customers.png) | Ba tab của dashboard |
