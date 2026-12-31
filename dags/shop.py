from datetime import datetime, timedelta

from airflow import DAG
from airflow.datasets import Dataset
from airflow.operators.python import PythonOperator


def run_job(cold=False):
    import pymysql
    from pyspark.sql import SparkSession

    spark = (
        SparkSession.builder.master("local[2]")
        .config("spark.sql.shuffle.partitions", "2")
        .appName("shop")
        .config("spark.ui.enabled", "false")
    )
    import os
    from pathlib import Path

    def credential(key):
        return Path("/run/secrets", key).read_text().strip()

    events = "/opt/airflow/logs/spark-events"
    os.makedirs(events, exist_ok=True)
    spark = spark.config("spark.eventLog.enabled", "true").config(
        "spark.eventLog.dir", "file:" + events
    )
    jars = ",".join(
        "/jars/" + name
        for name in (
            "mysql-connector-j-8.4.0.jar",
            "iceberg-spark-runtime-3.5_2.12-1.7.1.jar",
            "iceberg-aws-bundle-1.7.1.jar",
        )
    )
    if cold:
        for key, value in {
            "": "org.apache.iceberg.spark.SparkCatalog",
            ".catalog-impl": "org.apache.iceberg.nessie.NessieCatalog",
            ".uri": "http://nessie:19120/api/v2",
            ".ref": "main",
            ".warehouse": "s3://archive/warehouse",
            ".io-impl": "org.apache.iceberg.aws.s3.S3FileIO",
            ".s3.endpoint": "http://minio:9000",
            ".s3.path-style-access": "true",
            ".s3.access-key-id": "spark-writer",
            ".s3.secret-access-key": credential("minio_writer"),
        }.items():
            spark = spark.config("spark.sql.catalog.lake" + key, value)
    session = spark.config("spark.jars", jars).getOrCreate()
    try:
        source = "doris:9030/bronze" if cold else "mysql:3306/erp"
        frame = session.read.jdbc(
            f"jdbc:mysql://{source}?useSSL=false&allowPublicKeyRetrieval=true",
            "orders" if cold else "products",
            properties={
                "user": "shop_batch" if cold else "shop_reader",
                "password": credential("doris_batch" if cold else "mysql_reader"),
                "driver": "com.mysql.cj.jdbc.Driver",
            },
        )
        if cold:
            frame.filter("order_day < date_sub(current_date(),90)").createOrReplaceTempView(
                "old_orders"
            )
            expected = session.table("old_orders").count()
            if not expected:
                raise ValueError("Empty archive source")
            session.sql("CREATE NAMESPACE IF NOT EXISTS lake.shop")
            session.sql(
                "CREATE OR REPLACE TABLE lake.shop.orders USING iceberg AS SELECT * FROM old_orders"
            )
            actual = session.table("lake.shop.orders").count()
            if expected != actual:
                raise ValueError(f"Archive row mismatch: {expected} vs {actual}")
            print("Iceberg rows:", actual)
        else:

            def write(rows):
                from itertools import islice

                rows = iter(rows)
                with pymysql.connect(
                    host="doris",
                    port=9030,
                    user="shop_batch",
                    password=credential("doris_batch"),
                    autocommit=True,
                ) as db:
                    with db.cursor() as cur:
                        while chunk := list(islice(rows, 500)):
                            cur.executemany(
                                "INSERT INTO bronze.products VALUES (%s,%s,%s,%s,%s)",
                                [tuple(row) for row in chunk],
                            )

            frame.select(
                "product_id", "product_name", "category", "price", "stock"
            ).foreachPartition(write)
    finally:
        session.stop()


for name, cold, schedule in [("products_hourly", False, "@hourly"), ("archive_orders", True, None)]:
    with DAG(
        name, start_date=datetime(2025, 1, 1), schedule=schedule, catchup=False, max_active_runs=1
    ) as dag:
        PythonOperator(
            task_id="spark_load",
            python_callable=run_job,
            op_kwargs={"cold": cold},
            retries=2,
            retry_delay=timedelta(minutes=1),
            outlets=[] if cold else [Dataset("doris://bronze/products")],
        )
    globals()[name] = dag
