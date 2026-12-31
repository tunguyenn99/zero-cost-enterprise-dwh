# 03. Event log and consumer

**English** · [Tiếng Việt](README.vi.md)

**Status:** Accepted, version upgrade needed · **Tools:** Apache Kafka 3.9, Python consumer

## Context

CDC path B needs a place that keeps change events in order and lets a consumer read them again after a failure.

## Comparison

| Option | Strengths | Weaknesses for this lab | Licence |
|---|---|---|---|
| **Apache Kafka** (chosen) | Debezium targets it first. Runs as a single node in KRaft mode, without ZooKeeper | JVM memory use | Apache 2.0 |
| Redpanda | Speaks the Kafka protocol, one C++ binary, no JVM | The public source repository is now archived | Redpanda Community Edition License |
| Apache Pulsar | Separates serving from storage, multi-tenant | Brokers, BookKeeper and a metadata store: too much for one machine | Apache 2.0 |
| NATS JetStream | Very small and simple | Does not speak the Kafka protocol, so Kafka Connect cannot use it | Apache 2.0 |

| Loading Kafka into Doris | Strengths | Weaknesses for this lab |
|---|---|---|
| **Python consumer** (chosen) | Short and readable. Handles updates and deletes explicitly | Our code to maintain. One process |
| Doris Kafka Connector | No custom code, runs in Kafka Connect | Another plugin to pin and verify. Hides the logic the lab wants to teach |
| Doris Routine Load | Built into Doris | Debezium's before/after format needs mapping, especially deletes |

## Why these

- Kafka is the reference platform for Debezium, so problems are easy to look up.
- KRaft keeps it to one container.
- [consumer.py](../../../dwh/consumer.py) shows how a change event becomes an upsert or a delete, which is the point of this path.

## Costs

- Kafka 3.9 has been out of support since 3 July 2026.
- One broker has no redundancy, and the lab has no TLS or authentication for Kafka.

## Revisit when

Now: move to a supported 4.x release, then rerun `make kafka` and `make cdc-test`. Use the Doris connector if more tables are added.

Sources: [Kafka lifecycle](https://endoflife.date/apache-kafka), [Redpanda repository](https://github.com/redpanda-data/redpanda), [Pulsar architecture](https://pulsar.apache.org/docs/next/concepts-architecture-overview/)
