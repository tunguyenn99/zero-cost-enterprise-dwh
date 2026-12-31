import argparse
import random
import time

from faker import Faker

from dwh.connections import mysql, postgres

fake = Faker("vi_VN")
rng = random.Random()


def seed(pg, mysql):
    with mysql.cursor() as cur:
        for i in range(1, 101):
            category = rng.choice(["Sách", "Thời trang", "Điện tử", "Gia dụng"])
            cur.execute(
                "INSERT IGNORE INTO products VALUES (%s,%s,%s,%s,%s)",
                (i, f"{category} {i}", category, rng.randint(10, 900) * 1000, 500),
            )
        cur.execute("SELECT product_id, price FROM products")
        prices = dict(cur.fetchall())
    mysql.commit()
    with pg, pg.cursor() as cur:
        cur.executemany(
            "INSERT INTO customers VALUES (%s,%s,%s) ON CONFLICT DO NOTHING",
            [(i, fake.name(), fake.city()) for i in range(1, 201)],
        )
        cur.execute("SELECT count(*) FROM orders")
        if not cur.fetchone()[0]:
            for _ in range(1000):
                order(
                    cur,
                    prices,
                    fake.date_between(start_date="-180d"),
                    rng.choice(["paid", "paid", "cancelled"]),
                )
    return prices


def order(cur, prices, day=None, status="pending"):
    product = rng.choice(list(prices))
    qty = rng.randint(1, 5)
    cur.execute(
        """INSERT INTO orders(customer_id,product_id,qty,amount,status,order_day)
                   VALUES (%s,%s,%s,%s,%s,coalesce(%s,current_date))""",
        (rng.randint(1, 200), product, qty, prices[product] * qty, status, day),
    )


def tick(pg, mysql, prices, step):
    with pg, pg.cursor() as cur:
        order(cur, prices)
        cur.execute(
            """UPDATE orders SET status=%s WHERE order_id=
            (SELECT min(order_id) FROM orders WHERE status='pending'
             AND order_id < (SELECT max(order_id) FROM orders))""",
            (rng.choice(["paid"] * 4 + ["cancelled"]),),
        )
        if step % 10 == 0:
            cur.execute("""DELETE FROM orders WHERE order_id=(SELECT max(order_id)
                           FROM orders WHERE status='cancelled' AND order_day=current_date)""")
    with mysql.cursor() as cur:
        cur.execute(
            "UPDATE products SET stock=%s WHERE product_id=%s",
            (rng.randint(1, 500), rng.choice(list(prices))),
        )
    mysql.commit()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--ticks", type=int, default=-1)
    parser.add_argument("--delay", type=float, default=1)
    args = parser.parse_args()
    pg = postgres()
    erp = mysql("writer")
    prices = seed(pg, erp)
    print("Sources ready", flush=True)
    i = 0
    while args.ticks < 0 or i < args.ticks:
        i += 1
        tick(pg, erp, prices, i)
        time.sleep(args.delay)


if __name__ == "__main__":
    main()
