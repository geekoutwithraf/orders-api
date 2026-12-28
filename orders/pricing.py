"""Turn order lines into a total, in cents."""

from orders.catalog import PRODUCTS

BULK_QUANTITY = 10
BULK_PERCENT = 10


def to_cents(price):
    return round(price * 100)


def line_total(sku, quantity):
    total = to_cents(PRODUCTS[sku]["price"]) * quantity
    if quantity >= BULK_QUANTITY:
        total -= total * BULK_PERCENT // 100
    return total


def order_total(lines):
    return sum(line_total(line["sku"], line["quantity"]) for line in lines)
