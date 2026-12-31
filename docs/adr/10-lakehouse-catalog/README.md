# 10. Iceberg catalog

**English** · [Tiếng Việt](README.vi.md)

**Status:** Accepted · **Tools:** Project Nessie 0.102

![Chosen: Nessie. Compared with: Polaris, Lakekeeper, Unity Catalog, Hive](../images/10-tools.en.png)

## The basics

A **catalog** answers one question: "where is the current version of this table?". Every time Iceberg writes, it creates a new metadata file. Storage may hold dozens of them, so something has to say which one is right.

![Spark asks Nessie, Nessie points to the current metadata file, which lists the Parquet files](../images/10-catalog.en.svg)

It is like a library: MinIO is the shelves, Iceberg is each book's table of contents, and the catalog is the desk that knows which book is on which shelf.

<img src="../images/photo-card-catalog.jpg" width="480" alt="A library card catalog: the drawers hold no books, only where to find them.">

*A library card catalog: the drawers hold no books, only where to find them. Photo: [dfulmer](https://www.flickr.com/photos/28376044@N00/4350618884), [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/), resized.*

**Nessie** adds ideas from Git. Every change is a commit you can look back at. You can create a branch, try a change, check it and only then merge it into `main`, while people reading `main` notice nothing.

| Term | In plain words |
|---|---|
| Namespace | A group of tables, here `shop` |
| Commit | One recorded change |
| Branch / tag | A separate line of work / a label on one moment |
| Iceberg REST | A common standard for talking to a catalog over HTTP |
| Access control | Rules for who may read or change which table |

**Easy to confuse:** this catalog is for *machines* (Spark finding files). The data catalog in [record 13](../13-metadata-catalog/README.md) is for *people* (finding tables and their meaning).

**Try it:** after `make cold` and `archive_orders`, open http://localhost:19120 and look at the commit history of the `main` branch.

### In the lab

![The commit history of the main branch in Nessie](../../screenshots/nessie.png)

*The commit history of the main branch in Nessie.*

## Context

Iceberg needs a catalog that records which version of a table is current. A technical catalog like this is different from a data catalog for people ([record 13](../13-metadata-catalog/README.md)).

## Comparison

| Option | Strengths | Weaknesses for this lab |
|---|---|---|
| **Nessie** (chosen) | Git-style commits, branches and tags across tables. Small image, web UI | Smaller contributor group than Polaris. No access control in this setup |
| Apache Polaris | Iceberg REST standard with role-based access. Apache top-level project since February 2026 | More setup: principals, roles and grants |
| Lakekeeper | Light Rust service, Iceberg REST, access control | Needs PostgreSQL. No Git-style history |
| Unity Catalog | Covers tables, files and models | Closely tied to the Databricks and Delta ecosystem |
| Hive Metastore | Long supported by most engines | Old design, needs its own database |

The first four are open source under Apache 2.0, as is Hive.

## Why Nessie

- The commit history shows each archive run, which makes table versions easy to see and explain.
- It runs as one container with an embedded store.

## Costs

- Any process on the machine can change the catalog, because authentication is off. The port is bound to 127.0.0.1 only.
- Branches are not used yet, so the lab pays for a feature it only displays.
- The Spark job uses Nessie's own API instead of the Iceberg REST standard, which makes a later change of catalog harder.

## Revisit when

Several teams share the lake and need permissions (test Polaris). A cheap first step is to switch the Spark job to Nessie's Iceberg REST endpoint. After that, changing catalogs is mostly configuration.

Sources: [Nessie](https://projectnessie.org/), [Nessie Iceberg REST](https://projectnessie.org/guides/iceberg-rest/), [Polaris graduation](https://incubator.apache.org/projects/polaris.html), [Lakekeeper](https://github.com/lakekeeper/lakekeeper)
