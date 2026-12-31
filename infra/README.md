# Service setup

**English** · [Tiếng Việt](README.vi.md)

One folder per service. `compose.yaml` mounts these scripts into the containers.

| Path | Purpose | When it runs |
|---|---|---|
| `postgres/init.sh` | Tables, accounts and publications for CDC | First start with an empty volume |
| `mysql/init.sh` | Product table, writer and reader accounts | First start with an empty volume |
| `doris/start.sh` | Sets root and admin passwords, then starts Doris | Every start, passwords once |
| `minio/setup.sh` | Archive bucket and a limited account for Spark | `make cold` |
| `superset/start.sh` | Metadata, admin user and the read-only Doris connection | Every start |
| `airflow/` | Airflow image with Java, Spark and dbt, plus JAR download and checksums | `make batch` |
| `postgres/monitor.sh` | Read-only account for monitoring, safe to repeat | `make monitoring` |
| `prometheus/` | Scrape targets and alert rules | `make monitoring` |
| `grafana/` | Data source and the operations dashboard | `make monitoring` |
| `openmetadata/start.sh` | Loads credentials, migrates the database, starts the server | `make openmetadata` |

| Alert | Fires when |
|---|---|
| LayerUnavailable | A database has not answered for 2 minutes |
| BronzeBehindSource | Bronze differs from PostgreSQL by more than 100 orders for 10 minutes |
| GoldRevenueMismatch | Gold and Bronze revenue differ for 10 minutes |
| ReplicationSlotNearLimit | A slot holds more than 384 MB of the 512 MB limit |
| KafkaConsumerLag | The consumer is more than 1,000 events behind for 5 minutes |

Alerts appear in Prometheus and Grafana. Nothing sends email or chat messages. BronzeBehindSource also fires when no CDC path is running and the source keeps changing.

Changing an init script does not affect databases that already exist.
