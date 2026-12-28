.PHONY: run test infra-check deploy

run:
	python3 -m orders.app

test:
	python3 -m pytest -q

infra-check:
	terraform -chdir=infra fmt -check
	terraform -chdir=infra validate

deploy:
	terraform -chdir=infra apply -auto-approve
