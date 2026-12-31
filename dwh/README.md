# Python package

**English** · [Tiếng Việt](README.vi.md)

Everything that talks to the databases directly. It runs both on the host (`LOCAL=1`, set by the Makefile) and inside the generator and sink containers.

| File | Purpose | Run with |
|---|---|---|
| `connections.py` | Opens connections with one account per role. Reads passwords from `.local/secrets` or `/run/secrets` | imported |
| `generator.py` | Creates 2,000 customers, 100 products and 180 days of orders, then changes data every second | `make sources` |
| `warehouse.py` | Creates Bronze tables, users and grants. With `--snapshot`, reloads all three tables | `make warehouse`, `make demo` |
| `consumer.py` | Registers the Debezium connector and applies Kafka events to Doris | `make kafka` |
| `metrics.py` | Serves source and warehouse totals to Prometheus | `make monitoring` |
| `verify.py` | Compares Gold totals with Bronze | `make check` |

The simulated history is written once, when the source has fewer than 2,000 customers. Growth, sale days, category demand and cancel rates are constants at the top of `generator.py`.
