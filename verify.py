"""Reconcile dashboard benchmarks against the CSV snapshot."""
import csv
from pathlib import Path

def load(name):
    with (Path(__file__).parent/'datasets/raw_data'/(name+'.csv')).open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))

sales = load('fact_sales')
products = load('dim_products')
customers = load('dim_customers')
cost = {p['product_key']:int(p['cost']) for p in products}
clients = {row['customer_key'] for row in customers}
assert len(cost) == len(products) == 295
assert len(clients) == len(customers) == 18484
assert {x['customer_key'] for x in sales} == clients
assert len(sales) == 60398 and sum(not x['order_date'] for x in sales) == 19
assert len({x['product_key'] for x in sales}) == 130
orders = len({x['order_number'] for x in sales})
revenue = sum(int(x['sales_amount']) for x in sales)
profit = revenue - sum(int(x['quantity'])*cost[x['product_key']] for x in sales)
assert (orders, revenue, profit) == (27659, 29356250, 11685757)
print(f'{orders:,} orders | {revenue:,} sales | {revenue/orders:,.2f} AOV | {profit/revenue:.2%} gross margin')
