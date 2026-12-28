"""The HTTP layer. A plain WSGI app, so there is nothing to install."""

import json
import os
from wsgiref.simple_server import make_server

from orders.store import InvalidOrder, OrderStore


def create_app(store=None):
    store = store or OrderStore()

    def app(environ, start_response):
        def reply(status, body):
            start_response(status, [("Content-Type", "application/json")])
            return [json.dumps(body).encode()]

        method, path = environ["REQUEST_METHOD"], environ["PATH_INFO"]
        if method == "GET" and path == "/healthz":
            return reply("200 OK", {"ok": True})
        if method == "POST" and path == "/v1/orders":
            try:
                size = int(environ.get("CONTENT_LENGTH") or 0)
                body = json.loads(environ["wsgi.input"].read(size))
                return reply("201 Created", store.create(body.get("lines") if isinstance(body, dict) else None))
            except (json.JSONDecodeError, UnicodeDecodeError):
                return reply("400 Bad Request", {"error": "body must be JSON"})
            except InvalidOrder as err:
                return reply("422 Unprocessable Content", {"error": str(err)})
        if method == "GET" and path == "/v1/orders":
            return reply("200 OK", {"orders": store.all()})
        if method == "GET" and path.startswith("/v1/orders/"):
            raw = path.removeprefix("/v1/orders/")
            order = store.get(int(raw)) if raw.isascii() and raw.isdigit() else None
            if order:
                return reply("200 OK", order)
        return reply("404 Not Found", {"error": "not found"})

    return app


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8080"))
    print(f"orders-api on http://localhost:{port}")
    make_server("127.0.0.1", port, create_app()).serve_forever()
