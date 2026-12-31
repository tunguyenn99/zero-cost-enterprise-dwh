# Tests

**English** · [Tiếng Việt](README.vi.md)

| Path | Checks | Run with |
|---|---|---|
| `unit/test_pipeline.py` | CDC event handling, snapshot validation, simulated history | `make test` |
| `unit/test_security.py` | Generated credentials, Compose port and privilege rules, `.env.example` | `make test` |
| `integration/test_permissions.py` | Each database account can do its job and nothing more | `make permissions` |
| `integration/cdc_check.py` | One order travels from PostgreSQL to Doris and is deleted again | `make cdc-test` |

Unit tests need no services and run in CI. Integration checks need a running lab. Data tests live in [dbt/](../dbt/README.md).
