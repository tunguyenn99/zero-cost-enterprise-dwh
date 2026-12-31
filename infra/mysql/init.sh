#!/bin/sh
set -eu
MYSQL_PWD="$(cat /run/secrets/mysql_root)" mysql -uroot erp <<SQL
CREATE TABLE IF NOT EXISTS products (
 product_id INT PRIMARY KEY, product_name VARCHAR(100), category VARCHAR(40),
 price BIGINT, stock INT) CHARACTER SET utf8mb4;
CREATE USER 'shop_writer'@'%' IDENTIFIED BY '$(cat /run/secrets/mysql_writer)';
CREATE USER 'shop_reader'@'%' IDENTIFIED BY '$(cat /run/secrets/mysql_reader)';
GRANT SELECT, INSERT, UPDATE ON erp.products TO 'shop_writer'@'%';
GRANT SELECT ON erp.products TO 'shop_reader'@'%';
SQL
