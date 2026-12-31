# 04. Batch processing

**English** · [Tiếng Việt](README.vi.md)

**Status:** Accepted · **Tools:** Apache Spark 3.5 (local mode)

## Context

Two jobs run as batches: copy products from MySQL to Doris every hour, and archive orders older than 90 days to Iceberg.

## Comparison

| Option | Strengths | Weaknesses for this lab |
|---|---|---|
| **Spark** (chosen) | Mature Iceberg and Nessie integration. The same code runs locally or on a cluster | JVM start-up and memory are large for this little data |
| Polars or DuckDB | Fast on one machine, small to install | Less complete Iceberg writing with a Nessie catalog |
| Trino | SQL across many databases and Iceberg | A server that must stay on. Better at queries than scheduled jobs |
| Flink batch | One engine for streaming and batch | The archive job would need extra connectors and catalog setup |
| Plain Python | Enough for 100 products | No Iceberg writing. Would have to be rewritten as data grows |

## Why Spark

- The archive job decided it: Spark creates, replaces and reads back an Iceberg table through Nessie with a few lines of SQL.
- Reusing Spark for products avoids a second engine and shows the usual JDBC-to-warehouse pattern.
- Local mode runs inside the Airflow container, so there is no cluster to operate.

## Costs

- For 100 products, Spark is oversized. A short Python script would be faster. This was chosen for learning, not for performance.
- The Airflow image carries Java and Spark, and three JAR files must be verified by checksum.

## Revisit when

The archive no longer needs Iceberg, or Spark start-up becomes the slowest part of the schedule. Spark 3.5 is supported until November 2027.

Sources: [Spark lifecycle](https://endoflife.date/apache-spark), [Iceberg with Nessie](https://projectnessie.org/guides/iceberg-rest/)
