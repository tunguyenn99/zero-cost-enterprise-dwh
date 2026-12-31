# 06. Analytical warehouse

**English** · [Tiếng Việt](README.vi.md)

**Status:** Accepted · **Tools:** Apache Doris 4.1

## Context

The warehouse receives a stream of inserts, updates and deletes, and serves dashboards at the same time. BI tools and dbt must connect easily.

## Comparison

| Option | Strengths | Weaknesses for this lab | Licence |
|---|---|---|---|
| **Doris** (chosen) | Unique Key tables apply updates at write time. Works with MySQL clients. The project ships its own dbt adapter | Smaller community than ClickHouse. Frontend and backend processes use a lot of memory | Apache 2.0 |
| ClickHouse | Very fast scans, large community, also offers a MySQL interface | `ReplacingMergeTree` removes duplicates in the background at an unknown time, so exact counts need `FINAL` or similar | Apache 2.0 |
| StarRocks | Shares its origin with Doris. Primary Key tables update in real time | Equally heavy. No clear gain over Doris here | Apache 2.0 |
| DuckDB | No server, tiny footprint, excellent on one machine | Runs inside one process, so a stream writer and BI readers cannot easily share it | MIT |
| PostgreSQL | One database fewer to learn | Row storage slows large aggregations | PostgreSQL |
| BigQuery, Snowflake | No servers to run | Paid cloud services, against the zero-cost local goal | Proprietary |

## Why Doris

- Orders change status often. With merge-on-write, a query sees the latest version of each order without special syntax, so revenue matches the source.
- One MySQL-compatible port serves PyMySQL, Spark, Superset and Power BI.
- Separate accounts per role and per layer are plain SQL grants.

## Costs

- Doris is one of the largest memory users in the lab: 2.6 GB when measured on 31 December 2026. On an 8 GB machine, start the other services in groups.
- One replica and one bucket per table: fine for a lab, not a performance test. This record makes no speed claim, because no benchmark was run.

## Revisit when

Only one person uses the data and streaming is dropped (DuckDB would be much simpler), or data is mostly append-only events (test ClickHouse).

Sources: [Doris updates](https://doris.apache.org/docs/4.x/data-operate/update/update-overview/), [Doris MySQL protocol](https://doris.apache.org/docs/4.x/connection-integration/mysql-proto/), [ClickHouse ReplacingMergeTree](https://clickhouse.com/docs/engines/table-engines/mergetree-family/replacingmergetree), [ClickHouse MySQL interface](https://clickhouse.com/docs/interfaces/mysql), [StarRocks introduction](https://docs.starrocks.io/docs/introduction/StarRocks_intro/)
