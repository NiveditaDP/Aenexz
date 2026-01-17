def add_order(order_id, orders=None):
    if orders is None:
        orders = []
    orders.append(order_id)
    return orders

print(add_order(401))
print(add_order(402))
print(add_order(403))
