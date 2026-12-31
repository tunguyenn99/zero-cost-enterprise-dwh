# 01. Source databases and sample data

**English** · [Tiếng Việt](README.vi.md)

**Status:** Accepted · **Tools:** PostgreSQL 16, MySQL 8.4, Faker

## Context

The lab imitates a shop with two separate systems: orders and customers in one, products and stock (the ERP) in another. It needs changes that can be captured from the log, and data that is safe to publish.

## Comparison

| Database | Strengths | Weaknesses for this lab |
|---|---|---|
| **PostgreSQL** (chosen, orders) | Logical replication is built in. Publications limit CDC to one table | An idle replication slot holds WAL on disk |
| **MySQL** (chosen, products) | Common behind retail and ERP systems. Plain JDBC reads work well | A second engine to run and secure |
| MariaDB | Close to MySQL, fully community-run | Has drifted from MySQL, so connector support must be checked |
| SQL Server, Oracle | Common in large companies | Proprietary, with heavier images |

| Sample data | Strengths | Weaknesses for this lab |
|---|---|---|
| **Faker** (chosen) | Small Python library, MIT licence, easy to control with code | Values are random. Trends must be coded by hand |
| Mimesis | Similar to Faker, focused on speed | Speed is not a limit at 15,000 orders |
| SDV | Learns patterns from real tables | Needs real data to learn from, and is much heavier |
| Public datasets | Real behaviour | Static, so there is nothing for CDC to capture |

## Why these

- Two different engines force the lab to solve two ingestion problems: change capture and scheduled batch.
- PostgreSQL publications let the CDC account see `orders` only, which fits the access rules in [SECURITY.md](../../../SECURITY.md).
- Faker keeps writing after the first load, so CDC always has something to move. No real customer data is involved.

## Costs

- A stopped CDC path makes PostgreSQL keep WAL. The lab caps it at 512 MB, and a slot that passes the cap needs a new snapshot.
- Growth, weekend peaks and sale days are simulated in [generator.py](../../../dwh/generator.py). Do not read business meaning into them.

## Revisit when

A real source replaces the simulation, or before support ends: PostgreSQL 16 in November 2028, MySQL 8.4 in April 2032.

Sources: [PostgreSQL lifecycle](https://endoflife.date/postgresql), [MySQL lifecycle](https://endoflife.date/mysql)
