-include .env
export
export LOCAL=1
DC := docker compose
PY := .venv/bin/python
DBT := cd dbt && DBT_ENV_SECRET_DORIS="$$(cat ../.local/secrets/doris_dbt)" ../.venv/bin/dbt
.PHONY: demo env setup secrets sources warehouse models check flink kafka batch cold bi dashboard stop cdc-test test ci lint format docs status stop-cdc adminer monitoring openmetadata metadata

demo: setup
	@test -z "$$($(DC) --profile '*' ps --status running -q flink sink airflow)" || (echo 'Stop CDC and Airflow before a snapshot'; exit 1)
	$(MAKE) sources warehouse
	$(PY) -m dwh.warehouse --snapshot
	$(MAKE) models check

env:
	@test -f .env || cp .env.example .env

secrets:
	python3 tools/init_secrets.py

setup: env secrets
	uv sync --frozen

sources: secrets
	$(DC) up -d --build --wait pg mysql generator
	@for i in $$(seq 1 60); do $(DC) logs generator | grep -q 'Sources ready' && exit 0; sleep 2; done; exit 1

warehouse: setup
	$(DC) up -d --wait doris
	$(PY) -m dwh.warehouse

models:
	$(DBT) build --profiles-dir .

docs:
	$(DBT) docs generate --profiles-dir .

check:
	$(PY) -m dwh.verify

flink:
	@test -z "$$($(DC) --profile '*' ps --status running -q sink connect)" || (echo 'Run make stop-cdc first'; exit 1)
	$(DC) up -d --build flink

kafka:
	@test -z "$$($(DC) --profile '*' ps --status running -q flink)" || (echo 'Run make stop-cdc first'; exit 1)
	$(DC) up -d --build sink kafka-ui kafka-exporter

stop-cdc:
	$(DC) --profile '*' stop flink sink connect kafka-ui kafka-exporter kafka

batch:
	sh infra/airflow/jars.sh
	$(DC) up -d --build airflow

cold: secrets
	$(DC) up -d --wait minio nessie
	$(DC) run --rm bucket

bi:
	$(DC) up -d --wait superset

dashboard:
	$(DC) exec -T -e SUPERSET_PORT superset python < bi/dashboard.py

openmetadata: setup
	$(DC) up -d --wait omd
	@# Replaces the default admin password as soon as the server is up.
	@OMD_HOST="http://127.0.0.1:$${OMD_PORT:-18585}/api" $(PY) openmetadata/bot_token.py > /dev/null

# Structure comes from Doris. Descriptions and lineage come from dbt.
metadata: openmetadata
	$(PY) -m dwh.warehouse
	$(DBT) parse --profiles-dir .
	sh openmetadata/deploy.sh doris dbt

monitoring: warehouse
	$(DC) up -d --wait pg
	sh infra/postgres/monitor.sh
	$(DC) up -d --build --wait metrics prometheus grafana

adminer:
	$(DC) up -d adminer

stop:
	$(DC) --profile '*' stop

status:
	$(DC) --profile '*' ps -a

cdc-test:
	$(PY) -m tests.integration.cdc_check

format:
	.venv/bin/ruff format .

lint:
	.venv/bin/ruff check .
	.venv/bin/ruff format --check .

test:
	$(PY) -m pytest -q

ci: lint test
	$(DC) --profile '*' config -q
	cd dbt && DBT_ENV_SECRET_DORIS=offline ../.venv/bin/dbt parse --profiles-dir .

.PHONY: permissions
permissions:
	LAB_INTEGRATION=1 $(PY) -m pytest -q tests/integration/test_permissions.py
