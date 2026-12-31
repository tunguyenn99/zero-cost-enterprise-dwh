#!/bin/sh
# Runs inside the image: <print token> | run.sh [doris] [dbt]
# The token arrives on stdin so that it never shows in `docker inspect`.
set -eu
: "${OMD_HOST:?Set OMD_HOST to the OpenMetadata API address}"
IFS= read -r OMD_TOKEN || true
[ -n "$OMD_TOKEN" ] || { echo "No token on stdin" >&2; exit 1; }
export OMD_TOKEN
python /lab/preflight.py "$@"
for source in "$@"; do
    if [ "$source" = doris ]; then
        DORIS_PASSWORD=$(cat /run/secrets/doris_catalog)
        export DORIS_PASSWORD
    fi
    echo "Deploying $source metadata"
    metadata ingest -c "/lab/$source.yaml"
done
