# Architecture decision records

**English** · [Tiếng Việt](README.vi.md)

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
