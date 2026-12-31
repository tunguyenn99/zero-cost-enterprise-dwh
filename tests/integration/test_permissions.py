"""Read-only integration tests. Enable explicitly against a running lab."""

import os
from contextlib import closing

import pymysql
import pytest

from dwh.connections import doris, mysql, postgres

pytestmark = pytest.mark.skipif(
    os.getenv("LAB_INTEGRATION") != "1", reason="requires local databases"
)


def test_postgres_grants():
    with closing(postgres("cdc")) as db, db.cursor() as cur:
        cur.execute("""SELECT rolsuper, rolreplication,
            has_table_privilege('orders','SELECT'),
            has_table_privilege('orders','INSERT'),
            has_table_privilege('customers','SELECT')
            FROM pg_roles WHERE rolname=current_user""")
        assert cur.fetchone() == (False, True, True, False, False)
    with closing(postgres()) as db, db.cursor() as cur:
        cur.execute("SELECT rolsuper,rolreplication FROM pg_roles WHERE rolname=current_user")
        assert cur.fetchone() == (False, False)


def test_mysql_reader():
    with mysql() as db, db.cursor() as cur:
        cur.execute("SELECT count(*) FROM products")
        assert cur.fetchone()[0] > 0
        with pytest.raises(pymysql.Error) as exc:
            cur.execute("UPDATE products SET stock=stock WHERE 1=0")
        assert exc.value.args[0] == 1142


@pytest.mark.parametrize(
    "role,allowed,denied",
    [
        ("bi", "gold.daily_sales", "bronze.orders"),
        ("load", "bronze.orders", "bronze.products"),
        ("batch", "bronze.products", "gold.daily_sales"),
    ],
)
def test_doris_boundaries(role, allowed, denied):
    with doris(role) as db, db.cursor() as cur:
        cur.execute(f"SELECT count(*) FROM {allowed}")
        assert cur.fetchone()[0] > 0
        with pytest.raises(pymysql.Error):
            cur.execute(f"SELECT count(*) FROM {denied}")
