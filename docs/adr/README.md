# Architecture decision records

**English** · [Tiếng Việt](README.vi.md)

## New to this? Start here

Every record opens with **The basics**, which explains the ideas from the beginning with one shared example: an online shop and its order number 1001. You do not need to know any of the tools. Having seen a simple SQL query is enough.

**The whole project in one minute.** The shop writes orders to a database. The owner wants to know which category sells best, but asking that database directly is slow and gets in the way of selling. So the data is copied to a separate warehouse, cleaned and turned into reports:

| Step | Question | Name | Read |
|---|---|---|---|
| 1 | Where does data come from? | Sources (OLTP) | [01](01-sources/README.md) |
| 2 | How does it get to the warehouse? | Ingestion: CDC or batch | [02](02-change-data-capture/README.md), [03](03-event-log/README.md), [04](04-batch-processing/README.md) |
| 3 | Where is it kept for fast analysis? | Data warehouse (OLAP) | [06](06-warehouse/README.md) |
| 4 | How is it cleaned and calculated? | Transformation | [07](07-transformation/README.md) |
| 5 | Who looks at the result? | BI | [11](11-business-intelligence/README.md) |
| 6 | Who starts everything in the right order? | Orchestration | [05](05-orchestration/README.md) |
| 7 | Where does old data go? | Cold storage, lakehouse | [08](08-table-format/README.md), [09](09-object-storage/README.md), [10](10-lakehouse-catalog/README.md) |
| 8 | Is it working? What does this table mean? | Monitoring, data catalog | [12](12-monitoring/README.md), [13](13-metadata-catalog/README.md) |
| 9 | How does it all run on one machine? | Containers, CI/CD | [14](14-platform-and-admin/README.md) |

![Architecture of the lab: sources, ingestion, warehouse and analytics](../architecture/architecture.en.gif)

**The shortest path:** 01 → 02 → 06 → 07 → 11. These five follow one order from start to finish. Read the others when you need them.

**How to study:** read The basics, do the "Try it" part, and only then read the comparison. Run `make demo` once before you begin. On an 8 GB machine, run `make stop` when you move to another group of services, then `make sources warehouse` to bring back the databases. Your data is kept.

**What is an ADR?** An architecture decision record is a short note about one technical decision: the situation, the options, the reasons and the price. Someone who joins later can read *why* the system looks this way instead of guessing.

## All records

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
