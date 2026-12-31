#!/bin/sh
# Create or refresh the monitoring account. Runs on the host and is safe to repeat.
set -eu
docker compose exec -T pg psql -X -q -v ON_ERROR_STOP=1 -U postgres -d shop <<SQL
SELECT 'CREATE ROLE shop_monitor LOGIN'
WHERE NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'shop_monitor') \gexec
ALTER ROLE shop_monitor PASSWORD '$(cat .local/secrets/pg_monitor)';
GRANT SELECT ON orders TO shop_monitor;
SQL
