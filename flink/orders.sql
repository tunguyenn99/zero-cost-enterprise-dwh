SET 'execution.target' = 'local';
SET 'execution.checkpointing.interval' = '10 s';
SET 'parallelism.default' = '1';
SET 'table.dml-sync' = 'true';
CREATE TABLE src (
 order_id BIGINT, customer_id INT, product_id INT, qty INT, amount BIGINT,
 status STRING, order_day DATE, PRIMARY KEY(order_id) NOT ENFORCED
) WITH (
 'connector'='postgres-cdc','hostname'='pg','port'='5432','username'='shop_cdc',
 'password'='__PG_CDC__','database-name'='shop','schema-name'='public','table-name'='orders',
 'slot.name'='shop_flink','decoding.plugin.name'='pgoutput',
 'debezium.publication.autocreate.mode'='disabled','debezium.publication.name'='shop_flink_pub'
);
CREATE TABLE dest (
 order_id BIGINT, customer_id INT, product_id INT, qty INT, amount BIGINT,
 status STRING, order_day DATE, PRIMARY KEY(order_id) NOT ENFORCED
) WITH (
 'connector'='doris','fenodes'='127.0.0.1:8030','table.identifier'='bronze.orders',
 'username'='shop_load','password'='__DORIS_LOAD__','sink.label-prefix'='shop_orders',
 'sink.enable-2pc'='false','sink.enable-delete'='true',
 'sink.properties.format'='json','sink.properties.read_json_by_line'='true'
);
INSERT INTO dest SELECT * FROM src;
