from orders.pricing import line_total, order_total


def test_one_mug():
    assert line_total("mug", 1) == 1250


def test_one_cap():
    assert line_total("cap", 1) == 1999


def test_ten_or_more_gets_ten_percent_off():
    assert line_total("tote", 10) == 21600


def test_bulk_discount_on_a_price_with_odd_cents():
    assert line_total("cap", 10) == 17991


def test_order_adds_up_its_lines():
    lines = [{"sku": "mug", "quantity": 2}, {"sku": "tote", "quantity": 1}]
    assert order_total(lines) == 4900
