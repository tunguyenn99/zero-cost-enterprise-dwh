# Tools

**English** · [Tiếng Việt](README.vi.md)

`init_secrets.py` creates 27 random credentials in `.local/secrets`, one file per account. Run it with `make secrets`.

- A new lab gets the full set or nothing. A lab from an earlier version receives only the credentials added since. Existing files are never replaced.
- It stops if the lab has data volumes but no credentials, because new passwords would not match the databases. Restore the original files first.
- It rejects files with unsafe permissions or reused values.

See [SECURITY.md](../SECURITY.md) (Vietnamese) for changing passwords and backups.
