"""Create or refresh the sales dashboard. Run inside Superset after initialization.

Charts are matched by name, so running this again updates them in place.
"""

import json
import os
from pathlib import Path

import requests

TITLE = "Phân tích bán hàng"
COLORS = {
    "Sách": "#257de0",
    "Thời trang": "#f47230",
    "Điện tử": "#00b894",
    "Gia dụng": "#f2a600",
}
# Column headings shown in tables and tooltips.
LABELS = {
    "category": "Ngành hàng",
    "city": "Thành phố",
    "customer_id": "Mã khách",
    "days_of_cover": "Đủ hàng (ngày)",
    "last_order": "Đơn gần nhất",
    "month_label": "Tháng",
    "order_day": "Ngày đặt",
    "paid_orders": "Đơn đã thanh toán",
    "product_name": "Sản phẩm",
    "recency_days": "Số ngày chưa mua",
    "revenue_rank": "Hạng doanh thu",
    "revenue_vnd": "Doanh thu (đ)",
    "stock": "Tồn kho",
    "units_30d": "Bán 30 ngày",
}
BLUE = {"r": 37, "g": 125, "b": 224, "a": 1}

session = requests.Session()
base = "http://localhost:8088/api/v1/"
public = f"http://localhost:{os.getenv('SUPERSET_PORT') or 18088}"


def call(method, path, **kw):
    r = session.request(method, base + path, timeout=60, **kw)
    if not r.ok:
        raise RuntimeError(f"{method} {path}: {r.status_code} {r.text[:500]}")
    return r.json()


def listing(resource):
    return call("GET", f"{resource}/", params={"q": "(page_size:100)"})["result"]


def metric(label, sql):
    return {"expressionType": "SQL", "sqlExpression": sql, "label": label, "optionName": label}


def where(sql):
    return {"expressionType": "SQL", "clause": "WHERE", "sqlExpression": sql}


REVENUE = metric("Doanh thu (triệu đ)", "SUM(revenue_vnd) / 1000000")
ORDERS = metric("Đơn đã thanh toán", "SUM(paid_orders)")
AOV = metric("Giá trị đơn TB (nghìn đ)", "SUM(revenue_vnd) / SUM(paid_orders) / 1000")
CANCEL = metric("Tỷ lệ hủy", "SUM(cancelled_orders) / SUM(orders)")
CUSTOMERS = metric("Số khách", "COUNT(*)")
SPEND = metric("Chi tiêu TB (triệu đ)", "AVG(revenue_vnd) / 1000000")
COMPLETE = where("is_complete = 1")


def number(m, fmt, subtitle):
    return dict(viz_type="big_number_total", metric=m, y_axis_format=fmt, subheader=subtitle)


def bars(x, m, fmt, horizontal=False, **extra):
    return {
        "viz_type": "echarts_timeseries_bar",
        "x_axis": x,
        "metrics": [m],
        "groupby": [],
        "orientation": "horizontal" if horizontal else "vertical",
        "x_axis_sort": m["label"],
        "x_axis_sort_asc": horizontal,
        "xAxisForceCategorical": True,
        "y_axis_format": fmt,
        "show_value": True,
        "show_legend": False,
        "rich_tooltip": True,
        "row_limit": 100,
        **extra,
    }


def heatmap(x, y, m, fmt, **extra):
    return {
        "viz_type": "heatmap_v2",
        "x_axis": x,
        "groupby": y,
        "metric": m,
        "sort_x_axis": "alpha_asc",
        "sort_y_axis": "alpha_desc",
        "normalize_across": "heatmap",
        "linear_color_scheme": "schemeBlues",
        "legend_type": "continuous",
        "show_legend": False,
        "show_values": True,
        "show_percentage": False,
        "y_axis_format": fmt,
        "value_bounds": [None, None],
        "row_limit": 1000,
        **extra,
    }


# Tab -> rows of (chart name, dataset, width of 12, height, form data).
TABS = {
    "Tổng quan": [
        [
            ("Doanh thu", "sales_by_day", 3, 18, number(REVENUE, ",.0f", "triệu đồng")),
            ("Đơn đã thanh toán", "sales_by_day", 3, 18, number(ORDERS, ",d", "đơn")),
            ("Giá trị đơn trung bình", "sales_by_day", 3, 18, number(AOV, ",.0f", "nghìn đồng")),
            ("Tỷ lệ hủy đơn", "sales_by_day", 3, 18, number(CANCEL, ".1%", "trên tổng số đơn")),
        ],
        [
            (
                "Doanh thu theo ngày, trung bình 7 ngày",
                "sales_by_day",
                8,
                50,
                {
                    "viz_type": "echarts_timeseries_line",
                    "x_axis": "order_day",
                    "time_grain_sqla": "P1D",
                    "metrics": [REVENUE],
                    "groupby": ["category"],
                    "rolling_type": "mean",
                    "rolling_periods": 7,
                    "min_periods": 7,
                    "y_axis_format": ",.0f",
                    "x_axis_time_format": "%d/%m",
                    "adhoc_filters": [COMPLETE],
                    "show_legend": True,
                    "rich_tooltip": True,
                    "row_limit": 10000,
                },
            ),
            (
                "Doanh thu theo ngành hàng",
                "sales_by_day",
                4,
                50,
                bars("category", REVENUE, ",.0f", horizontal=True),
            ),
        ],
        [
            (
                "Doanh thu ngày theo thứ và tháng (triệu đ/ngày)",
                "sales_by_day",
                6,
                50,
                heatmap(
                    "weekday",
                    "month_label",
                    metric(
                        "Triệu đ mỗi ngày", "SUM(revenue_vnd) / COUNT(DISTINCT order_day) / 1000000"
                    ),
                    ",.0f",
                    adhoc_filters=[COMPLETE],
                ),
            ),
            (
                "Doanh thu theo thành phố",
                "sales_by_day",
                6,
                50,
                bars("city", REVENUE, ",.0f", horizontal=True),
            ),
        ],
        [
            (
                "Tỷ lệ hủy theo ngành hàng",
                "sales_by_day",
                6,
                44,
                bars("category", CANCEL, ".1%", horizontal=True),
            ),
            (
                "Tăng trưởng bình quân ngày so với tháng trước",
                "monthly_category",
                6,
                44,
                {
                    "viz_type": "pivot_table_v2",
                    "groupbyRows": ["category"],
                    "groupbyColumns": ["month_label"],
                    "metrics": [metric("Tăng trưởng", "MAX(daily_growth)")],
                    "adhoc_filters": [where("daily_growth IS NOT NULL")],
                    "valueFormat": "+.1%",
                    "metricsLayout": "COLUMNS",
                    "aggregateFunction": "Maximum",
                    "row_limit": 1000,
                },
            ),
        ],
    ],
    "Sản phẩm": [
        [
            (
                "Pareto: tỷ trọng doanh thu cộng dồn theo hạng sản phẩm",
                "product_performance",
                8,
                50,
                {
                    "viz_type": "echarts_timeseries_line",
                    "x_axis": "revenue_rank",
                    "metrics": [metric("Tỷ trọng cộng dồn", "MAX(cumulative_share)")],
                    "groupby": [],
                    "area": True,
                    "y_axis_format": ".0%",
                    "y_axis_bounds": [0, 1],
                    "truncateYAxis": True,
                    "x_axis_title": "Hạng sản phẩm theo doanh thu",
                    "x_axis_title_margin": 30,
                    "show_legend": False,
                    "rich_tooltip": True,
                    "row_limit": 1000,
                },
            ),
            (
                "Số sản phẩm theo hạng ABC",
                "product_performance",
                4,
                50,
                bars(
                    "abc_class",
                    metric("Số sản phẩm", "COUNT(*)"),
                    ",d",
                    x_axis_sort="abc_class",
                    x_axis_sort_asc=True,
                ),
            ),
        ],
        [
            (
                "Top 10 sản phẩm theo doanh thu",
                "product_performance",
                6,
                56,
                bars(
                    "product_name",
                    REVENUE,
                    ",.0f",
                    horizontal=True,
                    adhoc_filters=[where("revenue_rank <= 10")],
                ),
            ),
            (
                "Doanh thu theo khoảng giá",
                "product_performance",
                6,
                56,
                bars(
                    "price_band",
                    REVENUE,
                    ",.0f",
                    x_axis_sort="price_band",
                    x_axis_sort_asc=True,
                ),
            ),
        ],
        [
            (
                "Sản phẩm hạng A sắp hết hàng (dưới 14 ngày)",
                "product_performance",
                12,
                30,
                {
                    "viz_type": "table",
                    "query_mode": "raw",
                    "show_cell_bars": False,
                    "all_columns": [
                        "product_name",
                        "category",
                        "stock",
                        "units_30d",
                        "days_of_cover",
                        "revenue_rank",
                    ],
                    "adhoc_filters": [where("abc_class = 'A' AND days_of_cover < 14")],
                    "order_by_cols": [json.dumps(["days_of_cover", True])],
                    "column_config": {"days_of_cover": {"d3NumberFormat": ",.1f"}},
                    "row_limit": 50,
                },
            ),
        ],
    ],
    "Khách hàng": [
        [
            (
                "Khách đã mua",
                "customer_segments",
                4,
                18,
                number(CUSTOMERS, ",d", "khách có đơn đã thanh toán"),
            ),
            (
                "Khách mua lại",
                "customer_segments",
                4,
                18,
                number(
                    metric("Khách mua lại", "SUM(IF(paid_orders > 1, 1, 0)) / COUNT(*)"),
                    ".1%",
                    "mua từ hai đơn trở lên",
                ),
            ),
            (
                "Chi tiêu trung bình mỗi khách",
                "customer_segments",
                4,
                18,
                number(SPEND, ",.1f", "triệu đồng"),
            ),
        ],
        [
            (
                "Số khách theo phân khúc",
                "customer_segments",
                6,
                50,
                bars("segment", CUSTOMERS, ",d", horizontal=True),
            ),
            (
                "Doanh thu theo phân khúc",
                "customer_segments",
                6,
                50,
                bars("segment", REVENUE, ",.0f", horizontal=True),
            ),
        ],
        [
            (
                "Tỷ lệ khách quay lại theo tháng mua đầu tiên",
                "cohort_retention",
                12,
                56,
                heatmap(
                    "period",
                    "cohort",
                    metric("Tỷ lệ quay lại", "MAX(retention)"),
                    ".0%",
                    adhoc_filters=[where("months_since > 0")],
                ),
            ),
        ],
        [
            (
                "Khách giá trị cao có nguy cơ rời bỏ",
                "customer_segments",
                12,
                50,
                {
                    "viz_type": "table",
                    "query_mode": "raw",
                    "show_cell_bars": False,
                    "all_columns": [
                        "customer_id",
                        "city",
                        "last_order",
                        "recency_days",
                        "paid_orders",
                        "revenue_vnd",
                    ],
                    "adhoc_filters": [where("segment = 'Nguy cơ rời bỏ'")],
                    "order_by_cols": [json.dumps(["revenue_vnd", False])],
                    "column_config": {"revenue_vnd": {"d3NumberFormat": ",d"}},
                    "table_timestamp_format": "%d/%m/%Y",
                    "row_limit": 20,
                },
            ),
        ],
    ],
}


def ensure_dataset(name, database):
    found = next(
        (
            x["id"]
            for x in listing("dataset")
            if (x["table_name"], x["schema"], x["database"]["id"]) == (name, "gold", database)
        ),
        None,
    )
    if found is None:
        # Superset inspects a physical view with SHOW CREATE TABLE, which shop_bi may not run.
        # A query dataset needs nothing beyond SELECT on Gold.
        sql = f"SELECT * FROM gold.{name}"
        body = dict(database=database, schema="gold", table_name=name, sql=sql)
        found = call("POST", "dataset/", json=body)["id"]
    call("PUT", f"dataset/{found}/refresh")
    columns = [
        {
            "id": column["id"],
            "column_name": column["column_name"],
            "verbose_name": LABELS.get(column["column_name"]),
        }
        for column in call("GET", f"dataset/{found}")["result"]["columns"]
    ]
    call("PUT", f"dataset/{found}", json={"columns": columns})
    return found


def ensure_chart(name, dataset, form, dashboard, existing):
    form = {
        "datasource": f"{dataset}__table",
        "time_range": "No filter",
        "adhoc_filters": [],
        "color_picker": BLUE,
        "color_scheme": "supersetColors",
        **form,
    }
    body = dict(
        slice_name=name,
        datasource_id=dataset,
        datasource_type="table",
        viz_type=form["viz_type"],
        params=json.dumps(form),
        dashboards=[dashboard],
    )
    if name in existing:
        call("PUT", f"chart/{existing[name]}", json=body)
        return existing[name]
    return call("POST", "chart/", json=body)["id"]


def native_filter(key, name, column, dataset, kind="filter_select"):
    target = {} if kind == "filter_time" else {"datasetId": dataset, "column": {"name": column}}
    return {
        "id": f"NATIVE_FILTER-{key}",
        "name": name,
        "type": "NATIVE_FILTER",
        "filterType": kind,
        "targets": [target],
        "controlValues": {"multiSelect": True, "enableEmptyFilter": False},
        "defaultDataMask": {"extraFormData": {}, "filterState": {}},
        "cascadeParentIds": [],
        "scope": {"rootPath": ["TAB-0"], "excluded": []},
    }


def main():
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
    database = next(x["id"] for x in listing("database") if x["database_name"] == "Doris")

    dashboard = next((x["id"] for x in listing("dashboard") if x["dashboard_title"] == TITLE), None)
    existing = {}
    if dashboard is None:
        body = dict(dashboard_title=TITLE, published=True)
        dashboard = call("POST", "dashboard/", json=body)["id"]
    else:
        charts = call("GET", f"dashboard/{dashboard}/charts")["result"]
        existing = {x["slice_name"]: x["id"] for x in charts}

    names = {chart[1] for rows in TABS.values() for row in rows for chart in row}
    datasets = {name: ensure_dataset(name, database) for name in sorted(names)}

    layout = {
        "DASHBOARD_VERSION_KEY": "v2",
        "HEADER_ID": {"id": "HEADER_ID", "type": "HEADER", "meta": {"text": TITLE}},
    }

    def node(key, kind, parents, children, **meta):
        layout[key] = dict(id=key, type=kind, parents=parents, children=children, meta=meta)

    tabs = [f"TAB-{i}" for i in range(len(TABS))]
    node("ROOT_ID", "ROOT", [], ["TABS-0"])
    node("GRID_ID", "GRID", ["ROOT_ID"], [])
    node("TABS-0", "TABS", ["ROOT_ID"], tabs)
    for tab, (title, rows) in zip(tabs, TABS.items(), strict=True):
        above = ["ROOT_ID", "TABS-0"]
        row_keys = [f"ROW-{tab}-{i}" for i in range(len(rows))]
        node(tab, "TAB", above, row_keys, text=title)
        for row_key, row in zip(row_keys, rows, strict=True):
            chart_keys = [f"CHART-{row_key}-{i}" for i in range(len(row))]
            node(row_key, "ROW", [*above, tab], chart_keys, background="BACKGROUND_TRANSPARENT")
            for key, (name, dataset, width, height, form) in zip(chart_keys, row, strict=True):
                chart = ensure_chart(name, datasets[dataset], form, dashboard, existing)
                parents = [*above, tab, row_key]
                node(key, "CHART", parents, [], chartId=chart, width=width, height=height)
                layout[key]["meta"]["sliceName"] = name

    sales = datasets["sales_by_day"]
    # One series needs one color. Hues are reserved for product categories.
    forms = [chart[4] for rows in TABS.values() for row in rows for chart in row]
    single = {m["label"]: "#257de0" for form in forms for m in form.get("metrics", [])}
    metadata = {
        "label_colors": {**COLORS, **single},
        "cross_filters_enabled": True,
        "native_filter_configuration": [
            native_filter("time", "Thời gian", None, sales, "filter_time"),
            native_filter("category", "Ngành hàng", "category", sales),
            native_filter("city", "Thành phố", "city", sales),
        ],
    }
    body = dict(position_json=json.dumps(layout), json_metadata=json.dumps(metadata))
    call("PUT", f"dashboard/{dashboard}", json=body)
    print(f"{public}/superset/dashboard/{dashboard}/")


if __name__ == "__main__":
    main()
