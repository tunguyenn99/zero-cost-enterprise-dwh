# 08. Table format for cold storage

**English** · [Tiếng Việt](README.vi.md)

**Status:** Accepted · **Tools:** Apache Iceberg 1.7

![Chosen: Iceberg. Compared with: Delta Lake, Hudi, Parquet](../images/08-tools.en.png)

## The basics

**Hot and cold data:** this week's orders are read all the time (hot), and orders from half a year ago are rarely opened (cold). Cold data usually moves to cheaper storage, the way seldom-used things go to the attic.

To understand Iceberg, go through the layers:

```
Table (Iceberg)      "orders consists of files 1, 2, 3; version 7 is current"
  File (Parquet)     the actual data, stored by column and compressed
    Storage (MinIO)  the place that holds the files
```

- A **file format** such as Parquet says how data is arranged inside *one* file.
- A **table format** such as Iceberg says *which files* make up a table at each moment.

What happens without the table layer? Suppose a job is replacing 10 files and fails at the sixth. Readers would see 5 new files mixed with 5 old ones. With Iceberg, they keep seeing the old version until the new one is complete, then switch in one step.

![A failed overwrite of plain files leaves a mix. With Iceberg readers stay on the last complete version](../images/08-atomic.en.svg)

| Term | In plain words |
|---|---|
| Data lake | A cheap, flexible store for files of any kind |
| Lakehouse | A data lake with warehouse features, made possible by a table format |
| Snapshot | One version of a table at one moment |
| Time travel | Reading an older version of a table |
| Atomic | It succeeds completely or changes nothing |
| Schema evolution | Adding or changing columns without rewriting all the data |

**Try it:** compare the [data files](../../screenshots/minio-data.png) with the [metadata files](../../screenshots/minio.png) of the same table. The data is the Parquet layer, the metadata is the Iceberg layer.

### In the lab

![The Parquet data files of the table in MinIO](../../screenshots/minio-data.png)

*The Parquet data files of the table in MinIO.*

## Context

Orders older than 90 days are copied to cheap object storage. The copy must stay readable by other tools and must never be half-written.

## Comparison

| Option | Strengths | Weaknesses for this lab |
|---|---|---|
| **Iceberg** (chosen) | Open specification read by many engines, including Spark, Trino, Flink and Doris. Atomic snapshots | Needs a catalog. Old snapshots must be cleaned up |
| Delta Lake | Simple with Spark, no separate catalog required | Its ecosystem centres on Spark and Databricks |
| Apache Hudi | Designed for frequent upserts on the lake | More settings to tune. The archive never upserts |
| Plain Parquet | Simplest, read by everything | No transactions. A failed overwrite can leave mixed files |

All four are open source under Apache 2.0.

## Why Iceberg

- `archive_orders` replaces the whole table. With Iceberg, readers see the old or the new version, never a mix.
- Doris can read Iceberg, so cold data can later be queried next to hot data without copying it back.
- It is the format the Nessie catalog supports.

## Costs

- Iceberg needs a catalog and object storage, so three services exist for one archive table. For this data size, plain Parquet would be enough.
- Snapshots are not expired yet, so every run adds files.

## Revisit when

The archive needs frequent updates (test Hudi or Iceberg merge), or snapshot cleanup is added.

Sources: [Iceberg](https://iceberg.apache.org/), [Delta Lake](https://delta.io/), [Hudi](https://hudi.apache.org/)
