"""Prometheus metrics that compare the source with each warehouse layer."""

from contextlib import closing
from http.server import BaseHTTPRequestHandler, HTTPServer

from dwh.connections import doris, postgres

ORDERS = "SELECT count(*), coalesce(sum(CASE WHEN status='paid' THEN amount END), 0) FROM {}"
HELP = {
    "shop_layer_up": "1 when the layer answered the last query",
    "shop_orders": "Orders in the layer, any status",
    "shop_paid_revenue_vnd": "Paid revenue in the layer",
    "shop_slot_retained_bytes": "WAL kept for a replication slot",
    "shop_slot_active": "1 when a CDC client is attached to the slot",
}


def query(connect, sql):
    with closing(connect("monitor")) as db, db.cursor() as cur:
        cur.execute(sql)
        return cur.fetchall()


def collect():
    samples = []

    def attempt(layer, connect, sql, read):
        try:
            found = [sample for row in query(connect, sql) for sample in read(row)]
        except Exception as error:  # A stopped database is a normal, reportable state.
            print(f"{layer}: {type(error).__name__}", flush=True)
            samples.append(("shop_layer_up", {"layer": layer}, 0))
        else:
            samples.extend([("shop_layer_up", {"layer": layer}, 1), *found])

    def totals(layer):
        labels = {"layer": layer}
        return lambda row: [
            ("shop_orders", labels, row[0]),
            ("shop_paid_revenue_vnd", labels, row[1]),
        ]

    attempt("source", postgres, ORDERS.format("orders"), totals("source"))
    attempt("bronze", doris, ORDERS.format("bronze.orders"), totals("bronze"))
    attempt(
        "gold",
        doris,
        "SELECT coalesce(sum(revenue_vnd), 0) FROM gold.daily_sales",
        lambda row: [("shop_paid_revenue_vnd", {"layer": "gold"}, row[0])],
    )
    attempt(
        "replication",
        postgres,
        """SELECT slot_name, active,
                  coalesce(pg_wal_lsn_diff(pg_current_wal_lsn(), restart_lsn), 0)
           FROM pg_replication_slots""",
        lambda row: [
            ("shop_slot_active", {"slot": row[0]}, int(row[1])),
            ("shop_slot_retained_bytes", {"slot": row[0]}, row[2]),
        ],
    )
    return samples


def render(samples):
    lines = []
    for name, text in HELP.items():
        lines += [f"# HELP {name} {text}", f"# TYPE {name} gauge"]
        for metric, labels, value in samples:
            if metric == name:
                tags = ",".join(f'{key}="{label}"' for key, label in labels.items())
                lines.append(f"{name}{{{tags}}} {value}")
    return "\n".join(lines) + "\n"


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/metrics":
            self.send_error(404)
            return
        body = render(collect()).encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; version=0.0.4")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    HTTPServer(("", 9100), Handler).serve_forever()  # Reachable only on Compose networks.
