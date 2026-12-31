# 13. Data catalog

**English** · [Tiếng Việt](README.vi.md)

**Status:** Accepted · **Tools:** OpenMetadata 2.1

![Chosen: OpenMetadata. Compared with: DataHub, dbt Docs](../images/13-tools.en.png)

## The basics

**Metadata** is data that describes data. For a book, the text is the data, while the title, author and year are metadata. For the table `customer_segments`, metadata includes column names, data types, what each column means and what the table is built from.

A **data catalog** gathers metadata in one searchable place. It answers questions people ask in every company:

- "Which table should I use for revenue?"
- "What does the column `is_complete` mean?"
- "If I change the `orders` table, which reports are affected?"

The last one is answered by **lineage**, the path data takes:

![Read lineage forwards to see impact and backwards to find a cause](../images/13-lineage.en.svg)

Follow it from left to right to see what a change will affect. Follow it from right to left to find the cause of a wrong number.

| Term | In plain words |
|---|---|
| Metadata ingestion | A tool connects to the warehouse, reads the table structure and puts it in the catalog. It does not copy the data inside |
| Connector | The part that talks to one kind of system, such as Doris or dbt |
| Owner | The person responsible for a table |
| Data governance | Rules for who owns data, who may use it and how |
| Token | A secret string a program (here CI) uses to sign in |

**Try it:** open the [lineage screenshot](../../screenshots/openmetadata.png) and work out which tables `silver.order_details` is built from. If your machine has enough memory, run `make metadata` and explore it yourself.

### In the lab

![Lineage of silver.order_details in OpenMetadata](../../screenshots/openmetadata.png)

*Lineage of silver.order_details in OpenMetadata.*

## Context

People need to find a table, read what it means and see where it comes from. CI must be able to publish this from the repository.

## Comparison

| Option | Strengths | Weaknesses for this lab | Licence |
|---|---|---|---|
| **OpenMetadata** (chosen) | Server, database and search engine, no Kafka. Connectors for Doris and dbt | Still heavy: about 2.5 GB here | Apache 2.0 |
| DataHub | Streams metadata changes, large community | Needs Kafka too. Its quickstart asks for 8 GB of RAM plus 2 GB of swap, more than this lab can spare | Apache 2.0 |
| Apache Atlas | Mature governance and classification | Grew out of Hadoop, needs services the lab does not have | Apache 2.0 |
| Amundsen | Simple search for tables | Repository archived in 2026 | Apache 2.0 |
| dbt Docs only | Static site, no server | Covers dbt only. No owners, search across systems or API | Apache 2.0 |

## Why OpenMetadata

- It is the only full catalog in the table that fits beside Doris on an 8 GB machine, with other services stopped.
- Descriptions stay in the dbt files. The catalog is filled from them, so there is one place to edit.
- One [container image](../../../openmetadata/README.md) does the ingestion for both the lab and CI. The lab does not need a second Airflow for it.

## Costs

- It cannot run together with Kafka, Airflow and Superset on this machine.
- The official sizing advice is higher than what the lab gives it (8 GiB for the search engine alone). Expect slow starts.
- dbt test results are not published yet.
- Elasticsearch 9.3 follows OpenMetadata's recommendation but has been out of support since August 2026.

## Revisit when

OpenMetadata recommends a newer Elasticsearch, or real-time metadata events are needed (test DataHub on a larger machine).

Sources: [OpenMetadata requirements](https://docs.open-metadata.org/latest/deployment/minimum-requirements), [DataHub quickstart](https://docs.datahub.com/docs/quickstart), [Amundsen](https://github.com/amundsen-io/amundsen), [Elasticsearch lifecycle](https://endoflife.date/elasticsearch)
