FROM flink:1.20-scala_2.12-java17
ADD --checksum=sha256:824962c95462944d2a9a84507abaeb9df266062d2afdc6fb01e87a5aec85c6d2 --chown=flink:flink https://repo.maven.apache.org/maven2/org/apache/doris/flink-doris-connector-1.20/25.0.0/flink-doris-connector-1.20-25.0.0.jar /opt/flink/lib/doris.jar
ADD --checksum=sha256:8013e0ddc3c5bd28a28faf8146d738dfbba07a527bbb7f0e3a615a8e5425d9ab --chown=flink:flink https://repo.maven.apache.org/maven2/org/apache/flink/flink-sql-connector-postgres-cdc/3.4.0/flink-sql-connector-postgres-cdc-3.4.0.jar /opt/flink/lib/pg.jar
COPY orders.sql start.sh /opt/flink/
