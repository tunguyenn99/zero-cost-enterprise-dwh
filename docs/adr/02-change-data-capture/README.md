# 02. Change data capture

**English** · [Tiếng Việt](README.vi.md)

**Status:** Accepted, two paths kept on purpose · **Tools:** Flink CDC, Debezium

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
