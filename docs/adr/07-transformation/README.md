# 07. Transformation

**English** · [Tiếng Việt](README.vi.md)

**Status:** Accepted · **Tools:** dbt Core 1.12, dbt-doris 1.0

## Context

Raw Bronze tables must become clean Silver tables and Gold reports, with tests, documentation and a visible order of dependencies.

## Comparison

| Option | Strengths | Weaknesses for this lab | Licence |
|---|---|---|---|
| **dbt Core 1.x** (chosen) | SQL files with tests, docs and lineage. Doris adapter maintained in the Doris repository | A new major version (2.0, rewritten in Rust) is on its way in | Apache 2.0 |
| SQLMesh | Plans changes before applying them, virtual environments, column lineage | Supports Doris too, but OpenMetadata's lineage here is built on the dbt manifest | Apache 2.0 |
| Dataform | Similar to dbt, simple to use | Aimed at BigQuery | Apache 2.0 |
| Spark jobs | Full programming language | More code for plain SQL logic, and data leaves Doris and returns | Apache 2.0 |
| SQL scripts | Nothing to install | Order, tests and docs must be built by hand | None |

## Why dbt

- Doris does the computing. dbt only sends SQL, so it adds almost no load.
- One `dbt build` creates the models and runs the tests. A failed test stops the models that depend on it.
- More people know dbt than SQLMesh, which matters for a learning project.
- OpenMetadata reads descriptions and lineage straight from the dbt manifest ([record 13](../13-metadata-catalog/README.md)).

## Costs

- dbt Labs and Fivetran merged in June 2026, and Fivetran, which had bought the maker of SQLMesh, gave SQLMesh to the Linux Foundation in March 2026. The direction of both may change.
- The adapter must support a dbt version before the lab can use it.

## Revisit when

dbt-doris supports dbt 2.0, or the 1.x line stops receiving fixes. SQLMesh is the first alternative to test, because it already lists Doris as an engine.

Sources: [dbt repository](https://github.com/dbt-labs/dbt), [dbt-doris](https://github.com/apache/doris/tree/master/extension/dbt-doris), [SQLMesh engines](https://github.com/SQLMesh/sqlmesh/blob/main/docs/integrations/overview.md), [SQLMesh at the Linux Foundation](https://thenewstack.io/fivetran-donates-sqlmesh-lf/)
