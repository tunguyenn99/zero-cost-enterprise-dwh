# 06. Analytical warehouse

**English** · [Tiếng Việt](README.vi.md)

**Status:** Accepted · **Tools:** Apache Doris 4.1

![Chosen: Doris. Compared with: ClickHouse, StarRocks, DuckDB, PostgreSQL, BigQuery, Snowflake](../images/06-tools.en.png)

## The basics

A **data warehouse** is a database made for analysis that brings data from several sources together. Here, orders from PostgreSQL meet products from MySQL. Only then can you answer "which category sells best?".

| | OLTP (PostgreSQL, MySQL) | OLAP (Doris) |
|---|---|---|
| Used by | The shop application | Reports and analysis |
| Typical question | "What is the status of order 1001?" | "What is monthly revenue by category?" |
| Reads each time | A few rows, many columns | Very many rows, a few columns |
| Storage | By row | By column |

**Column storage** is why analytical databases are fast. To add up revenue, the machine reads only the `amount` column and skips the rest. Values in one column also resemble each other, so they compress better.

![To add up one column, row storage reads 12 cells and column storage reads 3](../images/06-row-column.en.svg)

The lab divides the warehouse into three layers, known as the **medallion architecture**:

| Layer | Like | Example |
|---|---|---|
| **Bronze** | Ingredients as delivered | Orders exactly as in the source |
| **Silver** | Washed and cut | Statuses written one way, with product and city names joined in |
| **Gold** | The finished dish | Daily revenue, customer groups |

![Bronze keeps raw rows, Silver cleans and joins them, Gold summarises them. Sample values](../images/06-medallion.en.svg)

Keeping raw Bronze means Silver and Gold can be rebuilt when a formula turns out to be wrong, without going back to the source.

| Term | In plain words |
|---|---|
| Unique Key | A Doris table type that keeps one row per key. Writing order 1001 again replaces the old row |
| Merge-on-write | Duplicates are resolved while writing, so reading has no extra work |
| FE / BE | The two parts of Doris: FE receives SQL and plans, BE stores and computes |

**Try it:** after `make demo`, run `make check` to compare Gold revenue with Bronze. If the two match, no money was lost along the way.

### In the lab

![A query on gold.daily_sales in the Doris web page](../../screenshots/doris.png)

*A query on gold.daily_sales in the Doris web page.*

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
