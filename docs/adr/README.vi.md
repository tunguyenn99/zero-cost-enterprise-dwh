# Hồ sơ quyết định kiến trúc (ADR)

[English](README.md) · **Tiếng Việt**

## Mới bắt đầu? Đọc phần này trước

Mỗi hồ sơ mở đầu bằng mục **Kiến thức nền**, giải thích khái niệm từ đầu bằng một ví dụ chung: cửa hàng bán online và đơn hàng số 1001. Bạn không cần biết trước công cụ nào, chỉ cần từng thấy một câu SQL đơn giản.

**Cả project trong một phút.** Cửa hàng ghi đơn vào database. Chủ cửa hàng muốn biết ngành hàng nào bán chạy, nhưng hỏi thẳng database đó vừa chậm vừa ảnh hưởng tới việc bán hàng. Vì vậy ta chép dữ liệu sang một kho riêng, làm sạch rồi vẽ báo cáo:

| Bước | Câu hỏi | Tên gọi | Đọc |
|---|---|---|---|
| 1 | Dữ liệu sinh ra ở đâu? | Nguồn (OLTP) | [01](01-sources/README.vi.md) |
| 2 | Chép sang kho bằng cách nào? | Ingestion: CDC hoặc batch | [02](02-change-data-capture/README.vi.md), [03](03-event-log/README.vi.md), [04](04-batch-processing/README.vi.md) |
| 3 | Lưu ở đâu để phân tích nhanh? | Kho dữ liệu (OLAP) | [06](06-warehouse/README.vi.md) |
| 4 | Làm sạch và tính chỉ số thế nào? | Transformation | [07](07-transformation/README.vi.md) |
| 5 | Ai xem kết quả? | BI | [11](11-business-intelligence/README.vi.md) |
| 6 | Ai ra lệnh chạy đúng thứ tự? | Orchestration | [05](05-orchestration/README.vi.md) |
| 7 | Dữ liệu cũ để ở đâu? | Lưu trữ lạnh, lakehouse | [08](08-table-format/README.vi.md), [09](09-object-storage/README.vi.md), [10](10-lakehouse-catalog/README.vi.md) |
| 8 | Có chạy đúng không? Bảng này nghĩa là gì? | Giám sát, danh mục dữ liệu | [12](12-monitoring/README.vi.md), [13](13-metadata-catalog/README.vi.md) |
| 9 | Chạy tất cả trên một máy bằng cách nào? | Container, CI/CD | [14](14-platform-and-admin/README.vi.md) |

![Kiến trúc của lab: nguồn, thu nạp, kho dữ liệu và phân tích](../architecture/architecture.vi.gif)

**Lộ trình ngắn nhất:** 01 → 02 → 06 → 07 → 11. Đọc xong năm hồ sơ này là hiểu trọn đường đi của một đơn hàng. Các hồ sơ còn lại đọc khi cần.

**Cách học:** đọc phần Kiến thức nền, làm phần "Thử ngay", rồi mới đọc bảng so sánh. Chạy `make demo` một lần trước khi thử. Trên máy 8 GB, chạy `make stop` khi chuyển sang nhóm dịch vụ khác, rồi chạy `make sources warehouse` để bật lại các database. Dữ liệu vẫn được giữ.

**ADR là gì?** Architecture Decision Record là một ghi chép ngắn về một quyết định kỹ thuật: bối cảnh, các lựa chọn, lí do và cái giá phải trả. Người vào sau đọc là biết *vì sao* hệ thống như vậy, không phải đoán.

## Danh sách hồ sơ

Mỗi hồ sơ so sánh một nhóm công cụ với các công cụ tương đương và giải thích lí do chọn. Tất cả được viết ngày 31/12/2026, sau khi lab đã dựng xong. Lí do được suy ra từ mã nguồn và cấu hình, không phải từ ghi chép lúc chọn. Hãy sửa lại nếu lí do thật của bạn khác.

| Hồ sơ | Đã chọn | So sánh với | Tình trạng |
|---|---|---|---|
| [01 Nguồn dữ liệu](01-sources/README.vi.md) | PostgreSQL, MySQL, Faker | MariaDB, SQL Server, Oracle, Mimesis, SDV | Giữ |
| [02 Bắt thay đổi (CDC)](02-change-data-capture/README.vi.md) | Flink CDC, Debezium | Debezium Server, Airbyte, truy vấn định kỳ | Giữ |
| [03 Log sự kiện](03-event-log/README.vi.md) | Kafka, consumer Python | Redpanda, Pulsar, NATS, connector của Doris | **Nâng cấp:** bản 3.9 hết hỗ trợ |
| [04 Xử lý theo lô](04-batch-processing/README.vi.md) | Spark | Polars, DuckDB, Trino, Flink | Giữ |
| [05 Điều phối](05-orchestration/README.vi.md) | Airflow | Dagster, Prefect, Kestra, cron | **Nâng cấp:** Airflow 2 hết hỗ trợ |
| [06 Kho dữ liệu](06-warehouse/README.vi.md) | Doris | ClickHouse, StarRocks, DuckDB, PostgreSQL, đám mây | Giữ |
| [07 Biến đổi dữ liệu](07-transformation/README.vi.md) | dbt | SQLMesh, Dataform, Spark, script SQL | Giữ |
| [08 Định dạng bảng](08-table-format/README.vi.md) | Iceberg | Delta Lake, Hudi, Parquet | Giữ |
| [09 Lưu trữ object](09-object-storage/README.vi.md) | MinIO | SeaweedFS, Garage, RustFS | **Thay thế:** đã ngừng bảo trì, image bị gỡ |
| [10 Catalog Iceberg](10-lakehouse-catalog/README.vi.md) | Nessie | Polaris, Lakekeeper, Unity Catalog, Hive | Giữ |
| [11 BI](11-business-intelligence/README.vi.md) | Superset, Power BI | Metabase, Lightdash, Redash, Tableau | Giữ |
| [12 Giám sát](12-monitoring/README.vi.md) | Prometheus, Grafana | VictoriaMetrics, Zabbix, Datadog | **Nâng cấp** trong tháng 1/2027 |
| [13 Danh mục dữ liệu](13-metadata-catalog/README.vi.md) | OpenMetadata | DataHub, Atlas, Amundsen, dbt Docs | Giữ |
| [14 Nền tảng và quản trị](14-platform-and-admin/README.vi.md) | Compose, uv, GitHub Actions, Adminer, Kafka UI | Kubernetes, Podman, Poetry, GitLab CI, Jenkins, Kafbat UI | **Thay thế** Kafka UI |

## Tiêu chí chung

1. Miễn phí và chạy được trên một máy 8 GB bộ nhớ.
2. Gần với công cụ doanh nghiệp dùng, vì project để học.
3. Cấu hình bằng file, để dựng lại lab từ Git.
4. Cấp được cho mỗi tác vụ một tài khoản giới hạn quyền.

Một số công cụ lớn hơn nhu cầu của lượng dữ liệu này, hồ sơ liên quan có nói rõ. Chưa chạy benchmark nên không hồ sơ nào xếp hạng tốc độ. Giấy phép, tình trạng repo và thời hạn hỗ trợ được kiểm tra ngày 31/12/2026. Các so sánh khác dựa trên hiểu biết chung về từng công cụ, nên hãy thử trước khi chuyển đổi.

## Thêm hồ sơ mới

Sao chép một thư mục có sẵn, dùng số tiếp theo và giữ nguyên các mục ở cả hai ngôn ngữ. Khi đổi quyết định, giữ hồ sơ cũ, đánh dấu đã thay thế và liên kết tới hồ sơ mới.
