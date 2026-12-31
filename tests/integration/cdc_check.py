"""Exercise a temporary order against the running local lab."""

import time

from dwh.connections import doris, postgres


def wait_for_status(dest, order_id, status):
    for _ in range(90):
        dest.execute("SELECT status FROM bronze.orders WHERE order_id=%s", (order_id,))
        if dest.fetchone() == status:
            print(order_id, status or "deleted", flush=True)
            return
        time.sleep(1)
    raise TimeoutError(f"Order {order_id} did not reach {status}")


if __name__ == "__main__":
    pg = postgres()
    pg.autocommit = True
    with pg.cursor() as src, doris() as db, db.cursor() as dest:
        src.execute("""INSERT INTO orders(order_id,customer_id,product_id,qty,amount,status,order_day)
                    VALUES (-nextval('orders_order_id_seq'),1,1,1,10000,'paid',current_date-1)
                    RETURNING order_id""")
        order_id = src.fetchone()[0]
        try:
            wait_for_status(dest, order_id, ("paid",))
            src.execute("UPDATE orders SET status='cancelled' WHERE order_id=%s", (order_id,))
            wait_for_status(dest, order_id, ("cancelled",))
        finally:
            src.execute("DELETE FROM orders WHERE order_id=%s", (order_id,))
        wait_for_status(dest, order_id, None)
