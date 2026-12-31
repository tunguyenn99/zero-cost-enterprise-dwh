"""Service-specific accounts. Host tooling reads the same files mounted by Compose."""

import os
from pathlib import Path

import psycopg2
import pymysql


def secret(name):
    directory = Path(".local/secrets") if os.getenv("LOCAL") == "1" else Path("/run/secrets")
    value = (directory / name).read_text().strip()
    if not value:
        raise ValueError(f"Empty secret: {name}")
    return value


def endpoint(service, internal, external):
    if os.getenv("LOCAL") == "1":
        port = os.getenv(f"{service.upper()}_PORT") or external
        return {"host": "127.0.0.1", "port": int(port)}
    return {"host": service, "port": internal}


def postgres(role="writer"):
    return psycopg2.connect(
        **endpoint("pg", 5432, 15432),
        user=f"shop_{role}",
        password=secret(f"pg_{role}"),
        dbname="shop",
        connect_timeout=10,
    )


def mysql(role="reader"):
    return pymysql.connect(
        **endpoint("mysql", 3306, 13306),
        user=f"shop_{role}",
        password=secret(f"mysql_{role}"),
        database="erp",
        connect_timeout=10,
    )


def doris(role="load"):
    return pymysql.connect(
        **endpoint("doris", 9030, 19030),
        user="root" if role == "root" else f"shop_{role}",
        password=secret(f"doris_{role}"),
        autocommit=True,
        connect_timeout=10,
    )
