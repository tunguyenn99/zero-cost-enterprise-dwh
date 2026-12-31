import datetime
import json
import time

import requests
from kafka import KafkaConsumer

from dwh.connections import doris

config = {
    "connector.class": "io.debezium.connector.postgresql.PostgresConnector",
    "database.hostname": "pg",
    "database.port": "5432",
    "database.user": "shop_cdc",
    "database.password": "${file:/run/secrets:pg_cdc}",
    "database.dbname": "shop",
    "topic.prefix": "shop",
    "plugin.name": "pgoutput",
    "slot.name": "shop_kafka",
    "publication.name": "shop_kafka_pub",
    "table.include.list": "public.orders",
    "publication.autocreate.mode": "disabled",
    "value.converter": "org.apache.kafka.connect.json.JsonConverter",
    "value.converter.schemas.enable": "false",
}


def changes(batch):
    latest = {}
    for records in batch.values():
        for msg in records:
            if not msg.value:
                continue
            event = json.loads(msg.value)
            row = event["after"]
            if row:
                row["order_day"] = datetime.date(1970, 1, 1) + datetime.timedelta(
                    days=row["order_day"]
                )
                latest[row["order_id"]] = row
            elif event["op"] == "d":
                latest[event["before"]["order_id"]] = None
    rows = [row for row in latest.values() if row]
    removed = [key for key, row in latest.items() if not row]
    return rows, removed


def main():
    for attempt in range(60):
        try:
            requests.put(
                "http://connect:8083/connectors/orders/config", json=config, timeout=10
            ).raise_for_status()
            break
        except requests.RequestException:
            if attempt == 59:
                raise
            time.sleep(4)

    consumer = KafkaConsumer(
        "shop.public.orders",
        bootstrap_servers="kafka:9092",
        group_id="doris",
        auto_offset_reset="earliest",
        enable_auto_commit=False,
    )
    with doris() as db, db.cursor() as cur:
        while True:
            batch = consumer.poll(timeout_ms=1000, max_records=500)
            if not batch:
                continue
            # Kafka preserves per-key order. Only the last event for each key is needed.
            rows, removed = changes(batch)
            if rows:
                cur.executemany(
                    """INSERT INTO bronze.orders VALUES (%(order_id)s,%(customer_id)s,
                    %(product_id)s,%(qty)s,%(amount)s,%(status)s,%(order_day)s)""",
                    rows,
                )
            if removed:
                cur.execute("DELETE FROM bronze.orders WHERE order_id IN %s", (tuple(removed),))
            consumer.commit()
            print(f"Committed {len(rows)} upserts, {len(removed)} deletes", flush=True)


if __name__ == "__main__":
    main()
