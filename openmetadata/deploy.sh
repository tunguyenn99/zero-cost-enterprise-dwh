#!/bin/sh
# Deploy to the lab's own OpenMetadata: sh openmetadata/deploy.sh [doris] [dbt]
# CI builds the same image and runs it directly. See .github/workflows/ci.yml.
set -eu
OMD_HOST="http://127.0.0.1:${OMD_PORT:-18585}/api"
export OMD_HOST
token=$(.venv/bin/python openmetadata/bot_token.py)
printf '%s\n' "$token" | docker compose run --rm -T --build omd-ingest "$@"
