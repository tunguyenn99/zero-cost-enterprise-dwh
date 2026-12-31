# 05. Orchestration

**English** · [Tiếng Việt](README.vi.md)

**Status:** Accepted, major upgrade needed · **Tools:** Apache Airflow 2.10

## Context

Something must start the Spark jobs, retry failures and run dbt only after new products arrive.

## Comparison

| Option | Strengths | Weaknesses for this lab | Licence |
|---|---|---|---|
| **Airflow** (chosen) | The most widely known option. Datasets start one DAG after another | Heavy for three DAGs. The major upgrade changes APIs | Apache 2.0 |
| Dagster | Built around data assets, strong dbt integration and local testing | New concepts to learn. Fewer teams run it | Apache 2.0 |
| Prefect | Ordinary Python functions, light to start | Asset lineage is less central | Apache 2.0 |
| Kestra | Workflows in YAML, many plugins, good UI | JVM server. Logic lives outside Python | Apache 2.0 |
| cron | Already on every Linux machine | No history, retries or dependencies between jobs | Part of the system |

## Why Airflow

- The project imitates an enterprise platform, and Airflow is what a reader is most likely to meet at work.
- `products_hourly` publishes a Dataset, and `dbt_build` starts from it. No guessing with fixed times.
- Standalone mode needs only one container.

## Costs

- Airflow 2 reached end of life on 22 April 2026. It gets no more security fixes. The lab binds it to 127.0.0.1 only.
- dbt lives in its own Python environment because its dependencies conflict with Airflow's.
- Standalone mode with SQLite is not suitable for production.

## Revisit when

Now: plan the move to Airflow 3. Imports and Datasets (called Assets in version 3) need changes in [dags/](../../../dags/README.md). If the DAGs are rewritten anyway, compare with Dagster first, because most of the work here is dbt models.

Sources: [Airflow supported versions](https://airflow.apache.org/docs/apache-airflow/stable/installation/supported-versions.html), [Airflow lifecycle](https://endoflife.date/apache-airflow)
