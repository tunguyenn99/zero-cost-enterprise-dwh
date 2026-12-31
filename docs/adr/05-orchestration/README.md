# 05. Orchestration

**English** · [Tiếng Việt](README.vi.md)

**Status:** Accepted, major upgrade needed · **Tools:** Apache Airflow 2.10

![Chosen: Airflow. Compared with: Dagster, Prefect, Kestra](../images/05-tools.en.png)

## The basics

**Orchestration** decides what runs, when, in which order, and what happens on failure. Musicians play the music, and the conductor tells them when. Airflow is the conductor: it does not process data itself, it calls Spark and dbt.

<img src="../images/photo-orchestra.jpg" width="480" alt="The conductor plays no instrument but tells everyone when to start. Airflow does the same for Spark and dbt.">

*The conductor plays no instrument but tells everyone when to start. Airflow does the same for Spark and dbt. Photo: [Peter Curbishley](https://www.flickr.com/photos/80942291@N00/44882276352), [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/), resized.*

Why not just use fixed times? Suppose products are copied at 1:00 and the report is built at 1:10. On a day when the copy takes 15 minutes, the report runs on old data and nobody notices. An orchestrator lets you say: "build the report only *after* the copy has finished".

![With fixed times a slow copy leads to a report on old data. With orchestration the report waits](../images/05-schedule.en.svg)

```
products_hourly  --when done-->  dbt_build  -->  Gold is up to date
  (retries twice on failure)
```

| Term | In plain words |
|---|---|
| DAG | A diagram of steps with a direction and no loops. Every Airflow workflow is a DAG |
| Task | One step in a DAG |
| Schedule | When it runs, for example every hour |
| Retry | Running again automatically after a failure |
| Dataset | A signal that "this data was just updated", used to start another DAG |
| Backfill | Running the job for days that have already passed |

**Try it:** in Airflow, switch on `dbt_build`, then run `products_hourly` by hand. When it finishes, `dbt_build` starts although you did not click it.

### In the lab

![The DAG list in Airflow](../../screenshots/airflow.png)

*The DAG list in Airflow.*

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
