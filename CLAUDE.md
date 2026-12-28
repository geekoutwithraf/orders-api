# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

- `make run`: start the server on http://localhost:8080 (override with `PORT`)
- `make test`: run all tests (the only check CI runs, on Python 3.12)
- `python3 -m pytest -q tests/test_app.py::test_health`: run a single test
- `make infra-check`: Terraform format check and validate
- `terraform -chdir=infra test`: Terraform tests, against a mocked AWS provider
- `make deploy`: runs `terraform apply -auto-approve` on `infra/`, changing real AWS resources with no confirmation. The README says deploys go through the platform team, so don't run it unless explicitly asked.

The app uses only the standard library; pytest is the only development dependency. No linter is configured.

## Money

- Money: `orders/catalog.py` holds prices as float dollars, as the shop team types them. `to_cents` in `pricing.py` converts each unit price with `round` (truncating loses a cent on some prices); everything after that, including the API's `total_cents`, is integer cents.

## README is out of date

Trust the code over `README.md` for running and endpoints: there is no `requirements.txt` or top-level `app.py`, the default port is 8080 (not 5000), and the order routes are `POST /v1/orders` and `GET /v1/orders/<id>`. `GET /healthz` is not listed there.
