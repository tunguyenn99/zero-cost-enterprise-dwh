import argparse
import datetime
import math
import random
import time
from collections import Counter

from faker import Faker
from psycopg2.extras import execute_values

from dwh.connections import mysql, postgres

fake = Faker("vi_VN")
rng = random.Random()

CUSTOMERS = 2_000
HISTORY_DAYS = 180
HISTORY_ORDERS = 15_000
CATEGORY_DEMAND = {"Sách": 1.0, "Thời trang": 1.8, "Điện tử": 1.2, "Gia dụng": 0.8}
CANCEL_RATE = {"Sách": 0.05, "Thời trang": 0.18, "Điện tử": 0.11, "Gia dụng": 0.08}


def daily_weight(day, start, days):
    """Growth, weekend peaks and double-day sales (9/9, 10/10, 11/11, 12/12)."""
    weight = 1 + 0.8 * (day - start).days / days
    if day.weekday() >= 5:
        weight *= 1.4
    if day.month == day.day and day.month >= 9:
        weight *= 3.5
    return weight


def history(products, today, days=HISTORY_DAYS, count=HISTORY_ORDERS, customers=CUSTOMERS):
    """Simulated past orders, oldest first, with repeat buyers and best sellers."""
    start = today - datetime.timedelta(days=days)
    calendar = [start + datetime.timedelta(days=i) for i in range(days)]
    # 40% of customers are there from the first day. The rest join over time.
    joined = {
        c: start + datetime.timedelta(days=max(0, rng.randint(-days * 2 // 3, days - 1)))
        for c in range(1, customers + 1)
    }
    loyalty = {c: min(rng.paretovariate(1.6), 8) for c in joined}
    # Most customers drift away within weeks. A few stay for the whole period.
    lifetime = {c: 5 + rng.expovariate(1 / 45) for c in joined}
    items = list(products)
    popularity = [CATEGORY_DEMAND[products[p][1]] * min(rng.paretovariate(1.3), 6) for p in items]
    chosen = rng.choices(calendar, [daily_weight(d, start, days) for d in calendar], k=count)
    rows = []
    for day, amount in sorted(Counter(chosen).items()):
        active = [c for c in joined if joined[c] <= day]
        weights = [
            max(loyalty[c] * math.exp(-(day - joined[c]).days / lifetime[c]), 1e-6) for c in active
        ]
        buyers = rng.choices(active, weights, k=amount)
        for customer, product in zip(buyers, rng.choices(items, popularity, k=amount), strict=True):
            price, category = products[product]
            qty = rng.choices([1, 2, 3, 4, 5], [55, 25, 12, 5, 3])[0]
            cancelled = rng.random() < CANCEL_RATE[category]
            status = "cancelled" if cancelled else "paid"
            rows.append((customer, product, qty, price * qty, status, day))
    return rows


def seed(pg, mysql):
    with mysql.cursor() as cur:
        for i in range(1, 101):
            category = rng.choice(list(CATEGORY_DEMAND))
            cur.execute(
                "INSERT IGNORE INTO products VALUES (%s,%s,%s,%s,%s)",
                (i, f"{category} {i}", category, rng.randint(10, 900) * 1000, 500),
            )
        cur.execute("SELECT product_id, price, category FROM products")
        products = {key: (price, category) for key, price, category in cur.fetchall()}
    mysql.commit()
    with pg, pg.cursor() as cur:
        cur.execute("SELECT count(*) FROM customers")
        # Labs created with the smaller seed receive the same history once.
        if cur.fetchone()[0] < CUSTOMERS:
            cur.executemany(
                "INSERT INTO customers VALUES (%s,%s,%s) ON CONFLICT DO NOTHING",
                [(i, fake.name(), fake.city()) for i in range(1, CUSTOMERS + 1)],
            )
            execute_values(
                cur,
                "INSERT INTO orders(customer_id,product_id,qty,amount,status,order_day) VALUES %s",
                history(products, datetime.date.today()),
            )
    return {key: price for key, (price, _) in products.items()}


def order(cur, prices, day=None, status="pending"):
    product = rng.choice(list(prices))
    qty = rng.randint(1, 5)
    cur.execute(
        """INSERT INTO orders(customer_id,product_id,qty,amount,status,order_day)
                   VALUES (%s,%s,%s,%s,%s,coalesce(%s,current_date))""",
        (rng.randint(1, CUSTOMERS), product, qty, prices[product] * qty, status, day),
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
