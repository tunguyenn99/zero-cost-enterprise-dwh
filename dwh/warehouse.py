import argparse
from contextlib import closing

from dwh.connections import doris, mysql, postgres, secret

GRANTS = {
    "load": {"bronze.orders": "SELECT_PRIV,LOAD_PRIV"},
    "batch": {"bronze.products": "SELECT_PRIV,LOAD_PRIV", "bronze.orders": "SELECT_PRIV"},
    "bi": {"gold.*": "SELECT_PRIV"},
    "monitor": {"bronze.orders": "SELECT_PRIV", "gold.daily_sales": "SELECT_PRIV"},
    # OpenMetadata reads table structure. Doris shows only what an account may select.
    "catalog": {"bronze.*": "SELECT_PRIV", "silver.*": "SELECT_PRIV", "gold.*": "SELECT_PRIV"},
    "dbt": {
        "bronze.*": "SELECT_PRIV",
        "silver.*": "SELECT_PRIV,CREATE_PRIV,DROP_PRIV,ALTER_PRIV",
        "gold.*": "SELECT_PRIV,CREATE_PRIV,DROP_PRIV,ALTER_PRIV",
    },
}


# Names stay in PostgreSQL. The warehouse only needs the key and the city.
SNAPSHOT_COLUMNS = {
    "orders": "order_id,customer_id,product_id,qty,amount,status,order_day",
    "products": "product_id,product_name,category,price,stock",
    "customers": "customer_id,city",
}


def bootstrap():
    with doris("root") as db, db.cursor() as c:
        for name in ("bronze", "silver", "gold"):
            c.execute(f"CREATE DATABASE IF NOT EXISTS {name}")
        for table, key, columns in [
            (
                "orders",
                "order_id",
                "order_id BIGINT NOT NULL, customer_id INT, product_id INT, qty INT, amount BIGINT, status VARCHAR(20), order_day DATE",
            ),
            (
                "products",
                "product_id",
                "product_id INT NOT NULL, product_name VARCHAR(100), category VARCHAR(40), price BIGINT, stock INT",
            ),
            ("customers", "customer_id", "customer_id INT NOT NULL, city VARCHAR(100)"),
        ]:
            c.execute(f"""CREATE TABLE IF NOT EXISTS bronze.{table} ({columns})
                UNIQUE KEY({key}) DISTRIBUTED BY HASH({key}) BUCKETS 1
                PROPERTIES ("replication_num"="1","enable_unique_key_merge_on_write"="true")""")

        for role, grants in GRANTS.items():
            user = f"shop_{role}"
            c.execute(
                f"CREATE USER IF NOT EXISTS '{user}'@'%%' IDENTIFIED BY %s",
                (secret(f"doris_{role}"),),
            )
            for table, privileges in grants.items():
                c.execute(f"GRANT {privileges} ON {table} TO '{user}'@'%'")


def stage(source, dest, table):
    if table not in SNAPSHOT_COLUMNS:
        raise ValueError("Unknown table")
    name = f"bronze.{table}_staging"
    dest.execute(f"DROP TABLE IF EXISTS {name}")
    dest.execute(f"CREATE TABLE {name} LIKE bronze.{table}")
    count = 0
    with source.cursor() as cur:
        cur.execute(f"SELECT {SNAPSHOT_COLUMNS[table]} FROM {table}")
        while rows := cur.fetchmany(500):
            dest.executemany(f"INSERT INTO {name} VALUES ({','.join(['%s'] * len(rows[0]))})", rows)
            count += len(rows)
    dest.execute(f"SELECT count(*) FROM {name}")
    if count == 0 or dest.fetchone()[0] != count:
        raise ValueError(f"Invalid snapshot of {table}")
    print(table, count)


def snapshot():
    with closing(postgres()) as pg, mysql() as erp, doris("root") as db, db.cursor() as dest:
        stage(pg, dest, "orders")
        stage(pg, dest, "customers")
        stage(erp, dest, "products")
        for table in ("products", "customers", "orders"):
            dest.execute(
                f'ALTER TABLE bronze.{table} REPLACE WITH TABLE {table}_staging PROPERTIES ("swap"="false")'
            )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--snapshot", action="store_true")
    args = parser.parse_args()
    bootstrap()
    if args.snapshot:
        snapshot()
