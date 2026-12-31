# Architecture decision records

[Tiếng Việt](#hồ-sơ-quyết-định-kiến-trúc-adr)

Each record compares one group of tools with their alternatives and explains the choice. All of them were written on 31 December 2026, after the lab was built. The reasons are reconstructed from the code and configuration, not from notes made at the time. Correct a record if your own reason was different.

| Record | Chosen | Compared with | State |
|---|---|---|---|
| [01 Sources](01-sources/README.md) | PostgreSQL, MySQL, Faker | MariaDB, SQL Server, Oracle, Mimesis, SDV | Keep |
| [02 Change data capture](02-change-data-capture/README.md) | Flink CDC, Debezium | Debezium Server, Airbyte, polling | Keep |
| [03 Event log](03-event-log/README.md) | Kafka, Python consumer | Redpanda, Pulsar, NATS, Doris connectors | **Upgrade:** 3.9 is out of support |
| [04 Batch processing](04-batch-processing/README.md) | Spark | Polars, DuckDB, Trino, Flink | Keep |
| [05 Orchestration](05-orchestration/README.md) | Airflow | Dagster, Prefect, Kestra, cron | **Upgrade:** Airflow 2 is out of support |
| [06 Warehouse](06-warehouse/README.md) | Doris | ClickHouse, StarRocks, DuckDB, PostgreSQL, cloud | Keep |
| [07 Transformation](07-transformation/README.md) | dbt | SQLMesh, Dataform, Spark, SQL scripts | Keep |
| [08 Table format](08-table-format/README.md) | Iceberg | Delta Lake, Hudi, Parquet | Keep |
| [09 Object storage](09-object-storage/README.md) | MinIO | SeaweedFS, Garage, RustFS | **Replace:** archived, images removed |
| [10 Iceberg catalog](10-lakehouse-catalog/README.md) | Nessie | Polaris, Lakekeeper, Unity Catalog, Hive | Keep |
| [11 BI](11-business-intelligence/README.md) | Superset, Power BI | Metabase, Lightdash, Redash, Tableau | Keep |
| [12 Monitoring](12-monitoring/README.md) | Prometheus, Grafana | VictoriaMetrics, Zabbix, Datadog | **Upgrade** in January 2027 |
| [13 Data catalog](13-metadata-catalog/README.md) | OpenMetadata | DataHub, Atlas, Amundsen, dbt Docs | Keep |
| [14 Platform and admin](14-platform-and-admin/README.md) | Compose, uv, GitHub Actions, Adminer, Kafka UI | Kubernetes, Podman, Poetry, GitLab CI, Jenkins, Kafbat UI | **Replace** Kafka UI |

## What guided every choice

1. Free to run on one machine with 8 GB of memory.
2. Close to what companies use, because the project is for learning.
3. Configured by files, so the lab can be rebuilt from Git.
4. Able to give each job its own limited account.

Some tools are larger than this amount of data needs. The records say so where it applies. No benchmark was run, so none of them ranks tools by speed. Licences, repository state and support dates were checked on 31 December 2026. Other comparisons rely on general knowledge of each tool, so test an alternative before switching.

## Add a record

Copy an existing folder, use the next number, and keep the same sections in both languages. When a decision changes, keep the old record, mark it as replaced and link to the new one.

# Hồ sơ quyết định kiến trúc (ADR)

Mỗi hồ sơ so sánh một nhóm công cụ với các công cụ tương đương và giải thích lí do chọn. Tất cả được viết ngày 31/12/2026, sau khi lab đã dựng xong. Lí do được suy ra từ mã nguồn và cấu hình, không phải từ ghi chép lúc chọn. Hãy sửa lại nếu lí do thật của bạn khác.

| Hồ sơ | Đã chọn | So sánh với | Tình trạng |
|---|---|---|---|
| [01 Nguồn dữ liệu](01-sources/README.md) | PostgreSQL, MySQL, Faker | MariaDB, SQL Server, Oracle, Mimesis, SDV | Giữ |
| [02 Bắt thay đổi (CDC)](02-change-data-capture/README.md) | Flink CDC, Debezium | Debezium Server, Airbyte, truy vấn định kỳ | Giữ |
| [03 Log sự kiện](03-event-log/README.md) | Kafka, consumer Python | Redpanda, Pulsar, NATS, connector của Doris | **Nâng cấp:** bản 3.9 hết hỗ trợ |
| [04 Xử lý theo lô](04-batch-processing/README.md) | Spark | Polars, DuckDB, Trino, Flink | Giữ |
| [05 Điều phối](05-orchestration/README.md) | Airflow | Dagster, Prefect, Kestra, cron | **Nâng cấp:** Airflow 2 hết hỗ trợ |
| [06 Kho dữ liệu](06-warehouse/README.md) | Doris | ClickHouse, StarRocks, DuckDB, PostgreSQL, đám mây | Giữ |
| [07 Biến đổi dữ liệu](07-transformation/README.md) | dbt | SQLMesh, Dataform, Spark, script SQL | Giữ |
| [08 Định dạng bảng](08-table-format/README.md) | Iceberg | Delta Lake, Hudi, Parquet | Giữ |
| [09 Lưu trữ object](09-object-storage/README.md) | MinIO | SeaweedFS, Garage, RustFS | **Thay thế:** đã ngừng bảo trì, image bị gỡ |
| [10 Catalog Iceberg](10-lakehouse-catalog/README.md) | Nessie | Polaris, Lakekeeper, Unity Catalog, Hive | Giữ |
| [11 BI](11-business-intelligence/README.md) | Superset, Power BI | Metabase, Lightdash, Redash, Tableau | Giữ |
| [12 Giám sát](12-monitoring/README.md) | Prometheus, Grafana | VictoriaMetrics, Zabbix, Datadog | **Nâng cấp** trong tháng 1/2027 |
| [13 Danh mục dữ liệu](13-metadata-catalog/README.md) | OpenMetadata | DataHub, Atlas, Amundsen, dbt Docs | Giữ |
| [14 Nền tảng và quản trị](14-platform-and-admin/README.md) | Compose, uv, GitHub Actions, Adminer, Kafka UI | Kubernetes, Podman, Poetry, GitLab CI, Jenkins, Kafbat UI | **Thay thế** Kafka UI |

## Tiêu chí chung

1. Miễn phí và chạy được trên một máy 8 GB bộ nhớ.
2. Gần với công cụ doanh nghiệp dùng, vì project để học.
3. Cấu hình bằng file, để dựng lại lab từ Git.
4. Cấp được cho mỗi tác vụ một tài khoản giới hạn quyền.

Một số công cụ lớn hơn nhu cầu của lượng dữ liệu này, hồ sơ liên quan có nói rõ. Chưa chạy benchmark nên không hồ sơ nào xếp hạng tốc độ. Giấy phép, tình trạng repo và thời hạn hỗ trợ được kiểm tra ngày 31/12/2026. Các so sánh khác dựa trên hiểu biết chung về từng công cụ, nên hãy thử trước khi chuyển đổi.

## Thêm hồ sơ mới

Sao chép một thư mục có sẵn, dùng số tiếp theo và giữ nguyên các mục ở cả hai ngôn ngữ. Khi đổi quyết định, giữ hồ sơ cũ, đánh dấu đã thay thế và liên kết tới hồ sơ mới.
