#!/bin/bash
set -eu
export SUPERSET_SECRET_KEY="$(cat /run/secrets/superset_key)"
superset db upgrade
superset init
python - <<'PY'
from pathlib import Path
from superset.app import create_app
from superset import db, security_manager

with create_app().app_context():
    from superset.models.core import Database
    if not security_manager.find_user(username="admin"):
        user = security_manager.add_user("admin", "Local", "Lab", "admin@example.org",
            security_manager.find_role("Admin"), Path("/run/secrets/superset_admin").read_text().strip())
        if not user:
            raise RuntimeError("Cannot create Superset administrator")
    conn = db.session.query(Database).filter_by(database_name="Doris").one_or_none()
    if conn is None:
        conn = Database(database_name="Doris")
        db.session.add(conn)
    password = Path("/run/secrets/doris_bi").read_text().strip()
    conn.set_sqlalchemy_uri(f"mysql://shop_bi:{password}@doris:9030/gold")
    db.session.commit()
PY
exec gunicorn --bind 0.0.0.0:8088 --workers 1 --threads 4 -t 120 'superset.app:create_app()'
