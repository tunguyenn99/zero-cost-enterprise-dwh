# Airflow DAGs

**English** · [Tiếng Việt](README.vi.md)

`shop.py` runs Spark locally inside the Airflow container. `transform.py` runs dbt.

| DAG | Schedule | What it does |
|---|---|---|
| `products_hourly` | every hour | Reads MySQL products over JDBC, upserts them into `bronze.products` |
| `dbt_build` | after each `products_hourly` load | Rebuilds the dbt models and runs every data test |
| `archive_orders` | manual | Writes orders older than 90 days to the Iceberg table `lake.shop.orders`, then checks the row count |

Start with `make batch`. Run `make cold` before triggering `archive_orders`. Spark tasks retry twice, one minute apart. dbt lives in its own virtual environment because its packages conflict with Airflow's. The image and JAR list are in [infra/airflow](../infra/README.md).
