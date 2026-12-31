# Retail data warehouse on one machine

**English** · [Tiếng Việt](README.vi.md)

This lab generates e-commerce transactions with Faker, syncs them to Apache Doris, transforms them with dbt and shows the results in Superset. The sample holds 2,000 customers, 100 products and 15,000 orders over 180 days. The data is simulated, with growth, weekend peaks, 9/9 to 12/12 sale days, best sellers and repeat buyers.

![Architecture: Faker, PostgreSQL and MySQL, ingestion through Flink, Kafka or Spark, Apache Doris with dbt, then Superset and Power BI](docs/architecture/architecture.en.gif)

Solid lines are data. Dashed lines are Airflow scheduling. Dotted lines are monitoring, metadata and viewers. [SVG version](docs/architecture/architecture.en.svg) · [Screenshots](docs/screenshots/README.md) · [Security and operations (Vietnamese)](SECURITY.md)

## The tools and what they do

| Tool | What it is for | Role in this lab |
|---|---|---|
| Faker | Generates fake data | Creates customers, products, orders and a steady stream of changes |
| PostgreSQL | Transactional database | Source of orders and customers, publishes changes through its WAL |
| MySQL | Transactional database | Source of products and stock, standing in for an ERP system |
| Flink CDC | Stream processing | Path A: reads PostgreSQL changes and writes straight to Doris |
| Debezium | Change data capture | Path B: turns PostgreSQL changes into Kafka events |
| Kafka | Event log | Path B: keeps events so the consumer can resume after a failure |
| Spark | Batch processing | Copies products from MySQL, archives old orders to Iceberg |
| Airflow | Scheduling | Runs and retries the Spark jobs, then rebuilds and tests the dbt models |
| Apache Doris | Analytical warehouse | Holds the Bronze, Silver and Gold layers |
| dbt | SQL transformation | Builds Silver and Gold, with tests and lineage docs |
| Iceberg | Table format | Cold-storage table with snapshots over Parquet files |
| MinIO | S3-compatible object storage | Holds the Iceberg files |
| Nessie | Versioned catalog | Records the current Iceberg tables in Git-like commits |
| Superset | Web BI | Three-tab sales dashboard |
| Power BI | Desktop BI | Reads Gold through Power Query |
| Prometheus | Metrics and alert rules | Collects row counts, revenue, replication and Kafka lag every 30 seconds |
| Grafana | Monitoring dashboards | Shows whether CDC keeps up and whether the layers agree |
| OpenMetadata | Data catalog | Explains each table and shows lineage from Bronze to Gold |
| Adminer, Kafka UI | Admin interfaces | Browse source data, topics and connectors |
| Docker Compose, uv | Operations | Run services, lock Python versions |
| GitHub Actions | CI/CD | Checks every push, then deploys metadata to OpenMetadata from `main` |

New to data engineering? The basics of each concept, the reasons for each choice and a comparison with the alternatives, are in the [architecture decision records](docs/adr/README.md).

## Data models and reports

| Layer | Model | Question it answers |
|---|---|---|
| Silver | `customers`, `products`, `order_details` | Clean data: one spelling per city, price bands, standard statuses |
| Gold | `daily_sales` | What is daily revenue by category? (Power BI source) |
| Gold | `sales_by_day` | How much was sold or cancelled, where, and on which weekday? |
| Gold | `monthly_category` | Which categories grew or shrank against last month? |
| Gold | `product_performance` | Which products make 80% of revenue, and which are running out? |
| Gold | `customer_segments` | Who are the best customers, and who is about to leave (RFM)? |
| Gold | `cohort_retention` | What share of first-time buyers return in each later month? |

![Overview tab of the Superset dashboard](docs/screenshots/superset-overview.png)

The other tabs cover [products](docs/screenshots/superset-products.png) and [customers](docs/screenshots/superset-customers.png). Dashboard labels are in Vietnamese. See [dbt/](dbt/README.md) and [bi/](bi/README.md) for details.

## First run

You need Linux x86-64, Docker Compose v2.24+, Python 3.12, uv, GNU Make and curl. The first run downloads images, libraries and JARs. On an 8 GB machine, run one group of services at a time. Run every command from the repository root.

```sh
make demo
make permissions
make check
make status
```

`make demo` creates `.env` and local credentials, starts the sources and Faker, creates the warehouse, loads a snapshot of three tables and runs dbt. Running it again **replaces the Bronze data**. Staging tables are checked before each swap, but the three swaps are not one transaction. Stop CDC and Airflow before reloading. To look at the current data only, use `make check`.

`make check` reconciles Gold orders and revenue with Bronze. Customers arrive only through the snapshot, not CDC, and without their names.

If you ran an earlier version with 200 customers, Faker adds the missing customers and order history the next time it starts. Run `make demo` again to load them.

## Configuration

| Location | Contents | Created by |
|---|---|---|
| `.env` | Host ports and MinIO images, no passwords | `make env`, copied from [.env.example](.env.example) |
| `.local/secrets/` | Passwords and keys, one file per account | `make secrets`, generated at random |

Git ignores both. If a port is taken, edit `.env` and rerun the `make` command for that service. Passwords stay out of `.env` because environment variables are visible in `docker inspect`. Compose mounts each file into `/run/secrets` of only the services that need it.

## Running each pipeline

After the demo, run one CDC path at a time. Flink runs a local SQL Client in the same network namespace as Doris, because the Doris backend advertises a loopback address.

```sh
make flink
make cdc-test
make stop-cdc

make kafka
make cdc-test
make stop-cdc
```

Wait for the connector to start before testing. The test creates an order with a negative ID, waits for Doris to receive it as paid, changes it to cancelled, then deletes it. Each connector keeps its own replication slot. If a delete was missed while switching paths, stop both and reload the snapshot.

| Command | What it does |
|---|---|
| `make sources` | Starts PostgreSQL, MySQL and Faker |
| `make warehouse` | Creates Doris schemas, tables and grants |
| `make models` | Runs dbt build |
| `make docs` | Generates dbt Docs in dbt/target |
| `make cold` | Starts MinIO and Nessie, creates the archive bucket and grants Spark access |
| `make batch` | Verifies JAR checksums, starts Airflow with local Spark |
| `make bi` | Starts Superset with a read-only connection |
| `make dashboard` | Creates or refreshes the sales dashboard. Manual edits to that dashboard are overwritten |
| `make monitoring` | Starts Prometheus and Grafana |
| `make openmetadata` | Starts OpenMetadata. Needs about 2.5 GB of memory |
| `make metadata` | Deploys table structure, descriptions and lineage to OpenMetadata |
| `make adminer` | Starts the source database browser |
| `make stop` | Stops the lab and keeps its volumes |

The products_hourly DAG reads MySQL over JDBC every hour and upserts products into Bronze. The dbt_build DAG runs after each successful load. Start cold storage before triggering archive_orders in Airflow. That DAG replaces lake.shop.orders with orders older than 90 days, then reads the table back to check the row count. Hot data stays in place and old snapshots are not cleaned up. As of 31 December 2026, Docker Hub no longer serves the default MinIO images, so a new machine must set MINIO_IMAGE and MC_IMAGE in `.env` to compatible images you may use. See [ADR 09](docs/adr/09-object-storage/README.md).

## Connections

This table uses the default ports from `.env.example`. Passwords are in the matching files under `.local/secrets/`. In Adminer, use the internal host names pg and mysql.

| Service | Address | Account / password file |
|---|---|---|
| PostgreSQL shop | 127.0.0.1 port 15432 | shop_writer / pg_writer |
| MySQL erp | 127.0.0.1 port 13306 | shop_reader / mysql_reader |
| [Doris](http://localhost:18030) | MySQL protocol, port 19030 | shop_bi / doris_bi |
| [Airflow](http://localhost:18080) | 18080 | admin, password in standalone_admin_password.txt under /opt/airflow |
| [Superset](http://localhost:18088) | 18088 | admin / superset_admin |
| [MinIO](http://localhost:19001) | 19001 | storageadmin / minio_root |
| [Nessie](http://localhost:19120) | 19120 | No authentication, can write to the catalog |
| [Grafana](http://localhost:13000) | 13000 | admin / grafana_admin |
| [Prometheus](http://localhost:19090) | 19090 | No authentication |
| [OpenMetadata](http://localhost:18585) | 18585 | admin@open-metadata.org / omd_admin |
| [Adminer](http://localhost:18081) | 18081 | Source accounts |
| [Kafka UI](http://localhost:18082) | 18082 | Read-only, no authentication |

To read the Airflow password, run `docker compose exec airflow cat /opt/airflow/standalone_admin_password.txt`. In Power BI Desktop, use MySQL Connector/NET and [Power Query](bi/sales.pq) with the shop_bi account. This part has not been tested on Windows.

## Development

Each folder has its own README.

| Path | Responsibility |
|---|---|
| [dwh/](dwh/README.md) | Connections, data generator, Kafka consumer, snapshot loader, reconciliation |
| [infra/](infra/README.md) | Init scripts per service, Airflow image and JAR checksums |
| [flink/](flink/README.md) | CDC SQL and an image with checksum-verified connectors |
| [dags/](dags/README.md) | Airflow DAGs and Spark jobs |
| [dbt/](dbt/README.md) | Models by layer, macros and SQL tests |
| [bi/](bi/README.md) | Superset dashboard and Power Query |
| [openmetadata/](openmetadata/README.md) | Metadata ingestion, used by the lab and CI |
| [tests/](tests/README.md) | unit/ runs alone, integration/ needs a running lab |
| [tools/](tools/README.md) | Creates the lab credentials |
| [docs/](docs/README.md) | Architecture diagrams, decision records (ADR) and screenshots |

```sh
make setup
make ci
# Once the warehouse and sources are running
make permissions
```

CI runs Ruff, pytest, Docker Compose validation and dbt parse. On `main`, a second job deploys dbt descriptions and lineage to OpenMetadata. It is skipped until you set `OMD_HOST` and `OMD_TOKEN`, as described in [openmetadata/](openmetadata/README.md). The permission tests need running databases. Use `uv lock` when changing dependencies, and commit both pyproject.toml and uv.lock.
