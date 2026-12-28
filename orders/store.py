"""Orders kept in memory. They are gone when the server stops."""

import itertools

from orders.catalog import PRODUCTS
from orders.pricing import order_total


class InvalidOrder(ValueError):
    pass


class OrderStore:
    def __init__(self):
        self._orders = {}
        self._ids = itertools.count(1)

    def create(self, lines):
        if not isinstance(lines, list) or not lines:
            raise InvalidOrder("an order needs at least one line")
        clean = []
        for line in lines:
            sku = line.get("sku") if isinstance(line, dict) else None
            quantity = line.get("quantity") if isinstance(line, dict) else None
            if sku not in PRODUCTS:
                raise InvalidOrder(f"unknown sku: {sku}")
            if type(quantity) is not int or quantity < 1:
                raise InvalidOrder("quantity must be a whole number, 1 or more")
            clean.append({"sku": sku, "quantity": quantity})
        order = {"id": next(self._ids), "lines": clean, "total_cents": order_total(clean), "status": "open"}
        self._orders[order["id"]] = order
        return order

    def get(self, order_id):
        return self._orders.get(order_id)

    def all(self):
        return list(self._orders.values())
