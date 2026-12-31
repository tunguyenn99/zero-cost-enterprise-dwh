# 08. Table format for cold storage

**English** · [Tiếng Việt](README.vi.md)

**Status:** Accepted · **Tools:** Apache Iceberg 1.7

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
