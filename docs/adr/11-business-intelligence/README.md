# 11. Business intelligence

**English** · [Tiếng Việt](README.vi.md)

**Status:** Accepted · **Tools:** Apache Superset 4.1, Power BI Desktop

![Chosen: Superset, Power BI. Compared with: Metabase, Lightdash, Redash, Tableau](../images/11-tools.en.png)

## The basics

**BI (business intelligence)** turns data into charts and reports that help people decide. It is the end of the pipeline, where users finally see the result.

A good dashboard starts from a question, not from a chart:

| Question | Suitable chart | Gold table |
|---|---|---|
| How does revenue change over time? | Line | `sales_by_day` |
| Which category is the largest? | Bar | `monthly_category` |
| Do customers come back? | Heatmap | `cohort_retention` |

The BI tool does not own the report data. When you open a dashboard, Superset sends SQL to Doris and draws the answer (it may reuse a recently saved result). That is why numbers should be calculated in Gold: every report shares one formula, and two reports never show two different revenues.

| Term | In plain words |
|---|---|
| Metric | The number you measure, such as revenue |
| Dimension | How you split that number: by day, city or category |
| Dataset | The table or query a chart uses |
| RFM | Grouping customers by how recently, how often and how much they buy |
| Cohort | Customers who share a starting point, such as a first purchase in September |
| Semantic layer | One place to define metrics for every tool |

**Try it:** run `make bi` and `make dashboard`, open http://localhost:18088, filter by one city on the first tab ("Tổng quan", overview) and see which numbers change.

### In the lab

![The overview tab of the Superset dashboard](../../screenshots/superset-overview.png)

*The overview tab of the Superset dashboard.*

![The customers tab: RFM groups and the cohort heatmap](../../screenshots/superset-customers.png)

*The customers tab: RFM groups and the cohort heatmap.*

## Context

Gold tables need a dashboard that anyone running the lab can open, and a route for people who already work in Power BI.

## Comparison

| Option | Strengths | Weaknesses for this lab | Licence |
|---|---|---|---|
| **Superset** (chosen, web) | Many chart types, SQL Lab, row-level security. Dashboards can be created by script | More complex to set up and use than Metabase | Apache 2.0 |
| **Power BI Desktop** (chosen, optional) | Very common in companies, strong data modelling | Windows only. Sharing with others needs a paid licence | Proprietary, free on the desktop |
| Metabase | Easiest for people who do not write SQL | Several governance features are in the paid edition | AGPL, plus a commercial part |
| Lightdash | Reads metrics directly from dbt | Doris support would need checking. Some features need a paid key | MIT, plus a commercial part |
| Redash | Quick SQL-to-chart tool | Fewer dashboard features | BSD 2-Clause |
| Tableau | Excellent visual exploration | Paid | Proprietary |

## Why these

- Superset connects to Doris with the MySQL protocol, through an account that can read Gold only.
- The whole dashboard is code in [bi/](../../../bi/README.md), so `make dashboard` rebuilds it on any machine.
- Power BI needs only one [Power Query file](../../../bi/sales.pq), which costs nothing to keep.

## Costs

- `make dashboard` overwrites manual edits to that dashboard.
- Superset uses SQLite for its own settings here, which is not suitable for several users.
- The Power BI connection has not been tested on Windows.

## Revisit when

Business users want to build their own charts (test Metabase), or metric definitions start to differ between tools (test Lightdash or a semantic layer).

Sources: [Superset databases](https://superset.apache.org/docs/databases/), [Power BI Desktop](https://learn.microsoft.com/power-bi/fundamentals/desktop-get-the-desktop), [Power BI licences](https://learn.microsoft.com/power-bi/fundamentals/end-user-license), [Metabase licence](https://github.com/metabase/metabase/blob/master/LICENSE.txt), [Lightdash](https://github.com/lightdash/lightdash)
