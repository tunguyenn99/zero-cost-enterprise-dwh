"""Run inside Superset after initialization."""

import json
import os
from pathlib import Path

import requests

session = requests.Session()
base = "http://localhost:8088/api/v1/"
public = f"http://localhost:{os.getenv('SUPERSET_PORT') or 18088}"


def call(method, path, **kw):
    r = session.request(method, base + path, timeout=30, **kw)
    r.raise_for_status()
    return r.json()


token = call(
    "POST",
    "security/login",
    json=dict(
        username="admin",
        password=Path("/run/secrets/superset_admin").read_text().strip(),
        provider="db",
    ),
)
session.headers["Authorization"] = "Bearer " + token["access_token"]
session.headers["X-CSRFToken"] = call("GET", "security/csrf_token/")["result"]
db = next(x for x in call("GET", "database/")["result"] if x["database_name"] == "Doris")
title = "Doanh thu cửa hàng"
for item in call("GET", "dashboard/")["result"]:
    if item["dashboard_title"] == title:
        print(f"{public}/superset/dashboard/{item['id']}/")
        raise SystemExit(0)
dataset = next(
    (
        x["id"]
        for x in call("GET", "dataset/")["result"]
        if x["table_name"] == "daily_sales"
        and x["schema"] == "gold"
        and x["database"]["id"] == db["id"]
    ),
    None,
)
if dataset is None:
    dataset = call(
        "POST", "dataset/", json=dict(database=db["id"], schema="gold", table_name="daily_sales")
    )["id"]
dashboard = call("POST", "dashboard/", json=dict(dashboard_title=title, published=True))["id"]
params = dict(
    datasource=f"{dataset}__table",
    viz_type="table",
    query_mode="raw",
    all_columns=["order_day", "category", "paid_orders", "units", "revenue_vnd"],
    order_by_cols=[json.dumps(["order_day", False])],
    row_limit=1000,
)
chart = call(
    "POST",
    "chart/",
    json=dict(
        slice_name="Doanh thu theo ngày và ngành hàng",
        datasource_id=dataset,
        datasource_type="table",
        viz_type="table",
        dashboards=[dashboard],
        params=json.dumps(params),
    ),
)["id"]
layout = {"DASHBOARD_VERSION_KEY": "v2"}
for node, kind, parent, children, meta in [
    ("ROOT_ID", "ROOT", [], ["GRID_ID"], {}),
    ("GRID_ID", "GRID", ["ROOT_ID"], ["ROW-1"], {}),
    ("ROW-1", "ROW", ["ROOT_ID", "GRID_ID"], ["CHART-1"], {"background": "BACKGROUND_TRANSPARENT"}),
    (
        "CHART-1",
        "CHART",
        ["ROOT_ID", "GRID_ID", "ROW-1"],
        [],
        {"chartId": chart, "width": 12, "height": 70},
    ),
]:
    layout[node] = dict(id=node, type=kind, parents=parent, children=children, meta=meta)
call("PUT", f"dashboard/{dashboard}", json=dict(position_json=json.dumps(layout)))
print(f"{public}/superset/dashboard/{dashboard}/")
