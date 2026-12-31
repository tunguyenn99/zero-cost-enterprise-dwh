# 12. Monitoring

**English** · [Tiếng Việt](README.vi.md)

**Status:** Accepted · **Tools:** Prometheus 3.17, Grafana 13.0

![Chosen: Prometheus, Grafana. Compared with: VictoriaMetrics, Zabbix, Datadog](../images/12-tools.en.png)

## The basics

**Monitoring** means measuring all the time to know whether a system is healthy. It is like a car's dashboard: you learn that fuel is low before the car stops.

<img src="../images/photo-fuel-gauge.jpg" width="480" alt="The warning light comes on before the car stops. A good alert does the same.">

*The warning light comes on before the car stops. A good alert does the same. Photo: [chrismetcalfTV](https://www.flickr.com/photos/73207064@N00/185202451), [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/), resized.*

With data, there are two kinds of health to measure:

| Kind | Question | Example in this lab |
|---|---|---|
| System | Is the service running, is it overloaded? | Does Doris answer? |
| Data | Is the data complete, correct and on time? | Does Bronze hold as many orders as the source? |

The second kind is often forgotten. A pipeline can be all green and still deliver wrong numbers.

How the two tools work together:

```
metrics.py offers numbers  <-- Prometheus collects them every 30 seconds and stores them
                                   |-- checks the alert rules
                                   `-- Grafana asks for numbers and draws charts
```

| Term | In plain words |
|---|---|
| Metric | A number measured over time, such as `shop_orders` |
| Label | A tag that tells numbers apart, such as `layer="bronze"` and `layer="source"` |
| Scrape | One visit by Prometheus to collect numbers |
| Exporter | A small program that turns another service's numbers into a form Prometheus reads |
| Alert rule | A condition for raising an alarm, such as "over 100 orders apart for 10 minutes" |
| Reconciliation | Comparing two places to be sure the numbers match |

Alert rules have a waiting time (10 minutes in the example) because CDC is always slightly behind. An alarm for a single missing order would ring constantly, and people would learn to ignore it.

**Try it:** run `make monitoring` and open Grafana at http://localhost:13000. Run `make stop-cdc`, wait a few minutes and watch Bronze fall behind the source.

### In the lab

![The operations dashboard in Grafana](../../screenshots/grafana.png)

*The operations dashboard in Grafana.*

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
