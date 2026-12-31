# Flink CDC

**English** · [Tiếng Việt](README.vi.md)

CDC path A: PostgreSQL to Doris without Kafka.

| File | Purpose |
|---|---|
| `orders.sql` | Source table, Doris sink and the streaming INSERT |
| `start.sh` | Fills in passwords from `/run/secrets` in a temporary file, then runs the SQL client |
| `Dockerfile` | Flink 1.20 with two connectors, verified by SHA-256 |

Run `make flink`, test with `make cdc-test`, stop with `make stop-cdc`. Do not run it alongside the Kafka path. Checkpoints are not kept across restarts. SQL client output is hidden because it echoes the passwords.
