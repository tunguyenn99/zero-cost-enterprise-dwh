# 02. Change data capture

**English** · [Tiếng Việt](README.vi.md)

**Status:** Accepted, two paths kept on purpose · **Tools:** Flink CDC, Debezium

![Chosen: Flink CDC, Debezium. Compared with: Airbyte](../images/02-tools.en.png)

## The basics

**Ingestion** means bringing data from source systems into the analytical warehouse. Think of moving goods from many shops to one central depot. There are two ways to move them:

| Way | How it works | Good when | In this lab |
|---|---|---|---|
| **Batch** | One large trip at fixed times | Data changes slowly and an hour's delay is fine | Products, once an hour |
| **Streaming** | Each new item leaves at once | Numbers are needed almost immediately | Orders |

![Batch collects changes and moves them on a schedule, streaming moves each one at once](../images/02-batch-streaming.en.svg)

**CDC (change data capture)** is a way of streaming that takes only *what has just changed* instead of copying the whole table. Rather than photocopying an entire notebook every day, you copy only the lines that were added, edited or crossed out.

CDC learns about changes from the database's own journal. PostgreSQL always writes every change to its **WAL** so it can recover after a crash. CDC reads that same journal, so it does not have to query the table again and again, and it sees deletes too.

The journey of order 1001:

![Each line in the journal becomes a CDC event and changes one row in the warehouse](../images/02-cdc.en.svg)

Each Debezium event has a `before` part and an `after` part. The receiver uses them to add, change or remove row 1001 in the warehouse.

| Term | In plain words |
|---|---|
| Snapshot | A full copy of a table at one moment, usually taken once before CDC takes over |
| Publication | The list of tables PostgreSQL agrees to send changes for |
| Replication slot | A bookmark: PostgreSQL remembers how far the reader got and keeps the unread part |
| Upsert | Update the row if it exists, insert it if it does not |
| Lag | The gap between a change in the source and its arrival in the warehouse |

**Try it:** after `make demo`, run `make flink`, wait a moment, then run `make cdc-test`. The test creates an order, changes its status, deletes it, and checks that all three steps reach Doris.

### In the lab

![Path A: the Flink job that streams orders into Doris](../../screenshots/flink.png)

*Path A: the Flink job that streams orders into Doris.*

![Path B: the Debezium connector shown in Kafka UI](../../screenshots/debezium.png)

*Path B: the Debezium connector shown in Kafka UI.*

## Context

New, changed and deleted orders must reach Doris without rescanning the whole table. Only one path runs at a time.

## Comparison

| Option | How it works | Strengths | Weaknesses for this lab |
|---|---|---|---|
| **Flink CDC** (path A) | Reads the database log and writes to Doris in one Flink job | Fewest moving parts. The whole pipeline is [one SQL file](../../../flink/orders.sql) | One reader per job. No replay log for other consumers |
| **Debezium on Kafka Connect** (path B) | Publishes each change as a Kafka event | Several consumers can read and replay the same events | Needs Kafka, Kafka Connect and a consumer |
| Debezium Server | Debezium without Kafka Connect, sends to other messaging systems | Lighter than path B | Still needs a target system and code to load Doris |
| Airbyte | Connector platform with a web UI. Its PostgreSQL CDC uses Debezium inside | Hundreds of connectors | Syncs on a schedule, runs a full platform, and uses Elastic License 2.0 |
| Polling by `updated_at` | A query on a timer | No extra tools | Misses deletes and changes between two polls |

## Why these

- Path A is the default suggestion: least memory and least code for one table and one target.
- Path B shows when a shared event log is worth its price: more than one consumer, or a need to replay.
- Both use the same PostgreSQL plugin (`pgoutput`) and pass the same `make cdc-test`, so they can be compared fairly.

## Costs

- Two paths mean two replication slots to watch. Running both at once writes the same rows twice.
- Flink checkpoints are not kept across restarts in this lab.

## Revisit when

A second system needs order events (keep only path B), or the project has to be simplified (keep only path A).

Sources: [Flink CDC](https://nightlies.apache.org/flink/flink-cdc-docs-stable/), [Debezium Server](https://debezium.io/documentation/reference/stable/operations/debezium-server.html), [Airbyte licence](https://github.com/airbytehq/airbyte/blob/master/LICENSE)
