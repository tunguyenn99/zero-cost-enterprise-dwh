# 03. Event log and consumer

**English** · [Tiếng Việt](README.vi.md)

**Status:** Accepted, version upgrade needed · **Tools:** Apache Kafka 3.9, Python consumer

![Chosen: Kafka, Consumer. Compared with: Redpanda, Pulsar, NATS](../images/03-tools.en.png)

## The basics

**Kafka is an event log**: a notebook where you only write at the end and never erase. Senders write events into it, and receivers read at their own speed.

Why put something in the middle? If the source sent events straight to the warehouse while it was down for maintenance, those events would be lost. With Kafka in between, they wait in the notebook until the warehouse is back. Several readers can also share one notebook: the warehouse, an email system, a fraud check.

![A Kafka topic is a numbered list. Writers add at the end and each reader keeps its own position](../images/03-log.en.svg)

| Term | In plain words |
|---|---|
| Topic | One notebook for one subject, here the changes to `orders` |
| Producer / consumer | The one who writes / the one who reads |
| Offset | The number of an event, which shows how far a reader has got |
| Broker | A Kafka server that holds topics |
| Partition | A topic split into parts so they can be read in parallel. Order is only guaranteed within one part |
| Kafka Connect | A framework that runs ready-made connectors such as Debezium |
| At-least-once | Every event is handled one or more times, so repeats can happen after a failure |

The consumer in this lab writes to Doris **first** and saves its offset afterwards. If it crashes in between, it reads some events again. That is harmless, because writing order 1001 twice still leaves one order 1001. An action that gives the same result however often you repeat it is called **idempotent**, and data work depends on it.

**Try it:** run `make kafka`, open Kafka UI at http://localhost:18082, go to the topic `shop.public.orders`, open a message and find `before`, `after` and `op`.

### In the lab

![Change events for orders in Kafka UI. Each line has its own offset](../../screenshots/kafka-messages.png)

*Change events for orders in Kafka UI. Each line has its own offset.*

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
