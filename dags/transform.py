from datetime import datetime, timedelta

from airflow import DAG
from airflow.datasets import Dataset
from airflow.operators.bash import BashOperator

# Runs after every successful products_hourly load. The project is mounted read-only,
# so dbt writes its artifacts and logs to /tmp.
with DAG(
    "dbt_build",
    start_date=datetime(2025, 1, 1),
    schedule=[Dataset("doris://bronze/products")],
    catchup=False,
    max_active_runs=1,
):
    BashOperator(
        task_id="build_and_test",
        bash_command="""
            export DBT_ENV_SECRET_DORIS="$(cat /run/secrets/doris_dbt)"
            exec /opt/dbt/bin/dbt build --project-dir /dbt --profiles-dir /dbt \
                --target-path /tmp/dbt/target --log-path /tmp/dbt/logs
        """,
        env={
            "DORIS_HOST": "doris",
            "DORIS_PORT": "9030",
            "DBT_SEND_ANONYMOUS_USAGE_STATS": "false",
        },
        append_env=True,
        retries=1,
        retry_delay=timedelta(minutes=2),
    )
