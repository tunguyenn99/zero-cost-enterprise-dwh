#!/bin/bash
set -euo pipefail
flag=/opt/apache-doris/fe/doris-meta/.credentials
root=$(cat /run/secrets/doris_root)
[[ "$root" =~ ^[0-9a-f]{48}$ ]] || exit 1

if [[ "${1:-}" == init ]]; then
    # Compose runs this one-shot container on loopback only, with no published ports.
    if [[ -f "$flag" ]]; then exit 0; fi
    admin=$(cat /run/secrets/doris_admin)
    [[ "$admin" =~ ^[0-9a-f]{48}$ ]] || exit 1
    /opt/doris-ci/entrypoint.sh &
    pid=$!
    shutdown() {
        kill -TERM "$pid" 2>/dev/null || true
        wait "$pid" || true
    }
    trap shutdown EXIT
    trap 'exit 1' INT TERM
    until /opt/doris-ci/health_check.sh >/dev/null 2>&1; do
        kill -0 "$pid" && (( SECONDS < 330 )) || exit 1
        sleep 2
    done
    mysql -uroot -h127.0.0.1 -P9030 <<SQL
SET PASSWORD FOR 'admin'@'%' = PASSWORD('$admin');
SET PASSWORD FOR 'root'@'%' = PASSWORD('$root');
SQL
    MYSQL_PWD="$root" mysql -uroot -h127.0.0.1 -P9030 -e 'SHOW DATABASES' >/dev/null
    MYSQL_PWD="$admin" mysql -uadmin -h127.0.0.1 -P9030 -e 'SHOW DATABASES' >/dev/null
    touch "$flag"
    exit 0
fi

[[ -f "$flag" ]] || { echo 'Doris initialization required' >&2; exit 1; }
# The upstream entrypoint probes FE with the mysql client during restart.
export MYSQL_PWD="$root"
exec /opt/doris-ci/entrypoint.sh
