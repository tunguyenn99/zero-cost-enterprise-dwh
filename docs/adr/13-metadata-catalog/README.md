# 13. Data catalog

**English** · [Tiếng Việt](README.vi.md)

**Status:** Accepted · **Tools:** OpenMetadata 2.1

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
