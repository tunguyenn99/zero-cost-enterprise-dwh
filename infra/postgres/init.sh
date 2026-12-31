#!/bin/sh
set -eu
psql -X -v ON_ERROR_STOP=1 -U postgres -d shop <<SQL
CREATE ROLE shop_writer LOGIN PASSWORD '$(cat /run/secrets/pg_writer)';
CREATE ROLE shop_cdc LOGIN REPLICATION PASSWORD '$(cat /run/secrets/pg_cdc)';
CREATE TABLE IF NOT EXISTS customers (
 customer_id INT PRIMARY KEY, full_name TEXT, city TEXT);
CREATE TABLE IF NOT EXISTS orders (
 order_id BIGSERIAL PRIMARY KEY, customer_id INT REFERENCES customers,
 product_id INT NOT NULL, qty INT NOT NULL, amount BIGINT NOT NULL,
 status VARCHAR(20) NOT NULL, order_day DATE NOT NULL);
ALTER TABLE orders REPLICA IDENTITY FULL;
GRANT SELECT, INSERT ON customers TO shop_writer;
GRANT SELECT, INSERT, UPDATE, DELETE ON orders TO shop_writer;
GRANT USAGE ON SEQUENCE orders_order_id_seq TO shop_writer;
GRANT SELECT ON orders TO shop_cdc;
CREATE PUBLICATION shop_flink_pub FOR TABLE orders;
CREATE PUBLICATION shop_kafka_pub FOR TABLE orders;
SQL
