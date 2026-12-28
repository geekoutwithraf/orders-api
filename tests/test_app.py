import io
import json

import pytest

from orders.app import create_app


@pytest.fixture
def call():
    app = create_app()

    def _call(method, path, body=None):
        raw = json.dumps(body).encode() if body is not None else b""
        seen = {}
        environ = {"REQUEST_METHOD": method, "PATH_INFO": path, "CONTENT_LENGTH": str(len(raw)), "wsgi.input": io.BytesIO(raw)}
        out = app(environ, lambda status, headers: seen.update(status=int(status[:3])))
        return seen["status"], json.loads(b"".join(out))

    return _call


def test_health(call):
    assert call("GET", "/healthz") == (200, {"ok": True})


def test_create_then_read_an_order(call):
    status, order = call("POST", "/v1/orders", {"lines": [{"sku": "mug", "quantity": 2}]})
    assert status == 201
    assert order["total_cents"] == 2500
    assert call("GET", f"/v1/orders/{order['id']}") == (200, order)


def test_list_returns_every_order(call):
    assert call("GET", "/v1/orders") == (200, {"orders": []})
    _, first = call("POST", "/v1/orders", {"lines": [{"sku": "mug", "quantity": 2}]})
    _, second = call("POST", "/v1/orders", {"lines": [{"sku": "tote", "quantity": 1}]})
    assert call("GET", "/v1/orders") == (200, {"orders": [first, second]})


@pytest.mark.parametrize("lines", [[], [{"sku": "nope", "quantity": 1}], [{"sku": "mug", "quantity": 0}]])
def test_bad_orders_are_refused(call, lines):
    assert call("POST", "/v1/orders", {"lines": lines})[0] == 422


def test_missing_order(call):
    assert call("GET", "/v1/orders/999")[0] == 404
