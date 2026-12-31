let
    Source = MySQL.Database("127.0.0.1:19030", "gold",
        [Query="SELECT order_day, category, paid_orders, units, revenue_vnd FROM gold.daily_sales"])
in
    Source
