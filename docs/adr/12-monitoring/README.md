# 12. Monitoring

**English** · [Tiếng Việt](README.vi.md)

**Status:** Accepted · **Tools:** Prometheus 3.17, Grafana 13.0

## Context

CDC can fail quietly: every container is up, yet orders stop arriving. The lab must show whether the layers still match the source.

## Comparison

| Option | Strengths | Weaknesses for this lab | Licence |
|---|---|---|---|
| **Prometheus** (chosen, metrics) | Doris publishes metrics in its format, and Kafka has a ready exporter. Alert rules are files in Git | Not meant for long retention | Apache 2.0 |
| **Grafana** (chosen, display) | Dashboards and data sources load from files. Reads many sources | One more service beside Superset | AGPL 3.0 |
| VictoriaMetrics | Works like Prometheus with less storage and longer retention | The benefits appear at a larger scale | Apache 2.0 |
| Zabbix | Complete server monitoring with built-in alerts | Focused on hosts, needs a database | AGPL 3.0 |
| Datadog | Nothing to operate | Paid, and sends data outside the machine | Proprietary |
| dbt tests only | Already present | Run only when dbt runs, and cannot see CDC lag | None |

## Why these

- The most useful numbers here are about data, not CPU. [metrics.py](../../../dwh/metrics.py) publishes row counts and revenue per layer, and Prometheus collects them with everything else.
- Alert rules and dashboards are files, so changes are reviewed like code.
- Superset stays for business questions, Grafana for "is the pipeline healthy?".

## Costs

- Alerts are only visible on screen. Nothing sends email or chat messages yet.
- Both versions have short support: Grafana 13.0 until 9 January 2027, Prometheus 3.17 until 22 January 2027.

## Revisit when

January 2027, for the version upgrade. Prometheus 3.13 has support until July 2027, so it needs fewer upgrades. Add Alertmanager when someone must be notified.

Sources: [Grafana lifecycle](https://endoflife.date/grafana), [Prometheus lifecycle](https://endoflife.date/prometheus), [VictoriaMetrics](https://github.com/VictoriaMetrics/VictoriaMetrics)
