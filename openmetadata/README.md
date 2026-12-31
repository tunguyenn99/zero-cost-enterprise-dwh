# OpenMetadata

**English** · [Tiếng Việt](README.vi.md)

A searchable catalog of the warehouse: what each table means, its columns, and where its data comes from.

| Source | What it adds | Deployed by |
|---|---|---|
| `doris.yaml` | Tables, views and columns in Bronze, Silver and Gold | `make metadata`, on the lab machine |
| `dbt.yaml` | Descriptions and lineage from the dbt project | `make metadata`, and CI on every push to `main` |

| File | Purpose |
|---|---|
| `Dockerfile`, `requirements.txt` | One image for both the lab and CI, with packages locked by hash |
| `run.sh` | Entry point. Reads the token from stdin |
| `preflight.py` | Fails the deploy when the server is unreachable, the token is rejected or the service is missing |
| `deploy.sh` | Deploys to the lab's own server |
| `bot_token.py` | Replaces the default admin password on first use, then prints the ingestion bot token |

## Run it on the lab

OpenMetadata uses about 2.5 GB of memory. On an 8 GB machine, run `make stop-cdc` first and stop Airflow, Superset and monitoring.

```sh
make openmetadata   # start the server
make metadata       # deploy structure, descriptions and lineage
```

Open http://localhost:18585 and sign in as `admin@open-metadata.org` with the password in `.local/secrets/omd_admin`. Run `make metadata` once before using CI, because dbt metadata attaches to tables that must already exist.

## Deploy from CI

The `deploy-metadata` job in `.github/workflows/ci.yml` runs after the checks pass on `main`. It is skipped until you set it up:

1. Give OpenMetadata an HTTPS address that GitHub can reach. A lab on `127.0.0.1` cannot be reached.
2. In the repository settings, add the **repository variable** `OMD_HOST`, for example `https://metadata.example.org/api`.
3. Create the environment `openmetadata`, limit it to the `main` branch, and add the secret `OMD_TOKEN` with the ingestion bot token.

To print the token of the lab server: `OMD_HOST=http://127.0.0.1:18585/api .venv/bin/python openmetadata/bot_token.py`. Treat it like a password.

This repository is public, so do not attach a self-hosted runner to reach a private server. A pull request from a fork could run code on that machine.

## Limits

dbt test results are not published. To change package versions, edit `requirements.in` and run `uv pip compile --python-version 3.11 --generate-hashes openmetadata/requirements.in -o openmetadata/requirements.txt`. Keep the version equal to the server image.
