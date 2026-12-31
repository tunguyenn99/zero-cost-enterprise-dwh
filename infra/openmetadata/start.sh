#!/bin/sh
# The image provides BusyBox only, so keep this POSIX.
set -eu
DB_USER_PASSWORD=$(cat /run/secrets/omd_db)
FERNET_KEY=$(cat /run/secrets/omd_fernet)
export DB_USER_PASSWORD FERNET_KEY
./bootstrap/openmetadata-ops.sh migrate
exec ./bin/openmetadata-server-start.sh conf/openmetadata.yaml
