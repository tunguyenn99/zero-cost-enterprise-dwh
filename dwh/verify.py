from dwh.connections import doris


def main():
    with doris("dbt") as db, db.cursor() as c:
        c.execute("""
            SELECT b.orders, b.amount, g.orders, g.amount
            FROM (SELECT count(*) AS orders, sum(amount) AS amount
                  FROM bronze.orders WHERE status='paid') b
            CROSS JOIN (SELECT sum(paid_orders) AS orders, sum(revenue_vnd) AS amount
                        FROM gold.daily_sales) g
        """)
        result = c.fetchone()
        expected, actual = result[:2], result[2:]
        if not expected[0] or expected != actual:
            raise RuntimeError(f"Bronze {expected} vs Gold {actual}")
        print(f"{actual[0]:,} paid orders, {actual[1]:,} VND")
        c.execute(
            "SELECT category, sum(revenue_vnd) FROM gold.daily_sales GROUP BY category ORDER BY 2 DESC"
        )
        for category, revenue in c:
            print(category, f"{revenue:,}")


if __name__ == "__main__":
    main()
