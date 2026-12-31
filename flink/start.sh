#!/bin/bash
set -euo pipefail
umask 077
sql=$(mktemp /run/job/orders.XXXXXXXX)
trap 'rm -f "$sql"' EXIT
pg=$(cat /run/secrets/pg_cdc)
load=$(cat /run/secrets/doris_load)
[[ "$pg" =~ ^[a-f0-9]{48}$ && "$load" =~ ^[a-f0-9]{48}$ ]]
while IFS= read -r line; do
    line=${line//__PG_CDC__/$pg}
    printf '%s\n' "${line//__DORIS_LOAD__/$load}"
done < orders.sql > "$sql"
# The SQL client echoes DDL, including credentials. Suppress statement output.
./bin/sql-client.sh -f "$sql" >/dev/null
