#!/bin/sh
set -eu
mkdir -p .jars
for path in com/mysql/mysql-connector-j/8.4.0/mysql-connector-j-8.4.0.jar org/apache/iceberg/iceberg-spark-runtime-3.5_2.12/1.7.1/iceberg-spark-runtime-3.5_2.12-1.7.1.jar org/apache/iceberg/iceberg-aws-bundle/1.7.1/iceberg-aws-bundle-1.7.1.jar; do
  target=".jars/${path##*/}"
  if [ ! -s "$target" ]; then
    curl --retry 3 -fsSL "https://repo.maven.apache.org/maven2/$path" -o "$target.tmp"
    mv "$target.tmp" "$target"
  fi
done
sha256sum --check infra/airflow/jars.sha256
