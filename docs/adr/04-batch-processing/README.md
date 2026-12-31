# 04. Batch processing

**English** · [Tiếng Việt](README.vi.md)

**Status:** Accepted · **Tools:** Apache Spark 3.5 (local mode)

![Chosen: Spark. Compared with: Polars, DuckDB, Trino, Flink, Python](../images/04-tools.en.png)

## The basics

**Batch processing** means collecting data and handling it in one go on a schedule, like doing laundry once you have a full load. It is simple and easy to repeat after a failure. The price is that data is not immediate.

<img src="../images/photo-laundromat.jpg" width="480" alt="Batch processing is like laundry: wait for a full load, then wash it all at once.">

*Batch processing is like laundry: wait for a full load, then wash it all at once. Photo: [rick](https://www.flickr.com/photos/35034361412@N01/2285688554), [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/), resized.*

**Spark** is a tool for processing large data. Its main idea is to divide the work: cut the data into parts, let many machines (or CPU cores) work at once, then combine the results. This lab runs Spark on one machine with two threads, but code written this way can also run on a cluster.

![Spark splits a table into parts, processes them in parallel and combines the result](../images/04-split-work.en.svg)

A batch job usually has three steps, known as **ETL**:

```
Extract   -> read the products table from MySQL
Transform -> keep only the columns that are needed
Load      -> write to bronze.products in Doris
```

If raw data is loaded first and transformed inside the warehouse, it is called **ELT**. This lab is mostly ELT: Spark just copies, and dbt does the transforming ([record 07](../07-transformation/README.md)).

| Term | In plain words |
|---|---|
| Job | One run of a process from start to finish |
| DataFrame | A table inside a program, like a spreadsheet split into parts |
| Partition | One part of the data, handled by one thread |
| JDBC | The standard way for Java programs to connect to databases |
| Full load / incremental | Copy the whole table / copy only what is new |

**Try it:** run `make batch`, open Airflow at http://localhost:18080, switch on and run `products_hourly`, then read the log of the `spark_load` task.

### In the lab

![A finished products_hourly job in Spark History Server](../../screenshots/spark.png)

*A finished products_hourly job in Spark History Server.*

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
