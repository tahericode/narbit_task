.PHONY: setup install-dev install test lint format migrate upgrade downgrade run docker-up docker-down clean

setup:
	python -m venv venv
	. venv/bin/activate && pip install --upgrade pip && pip install -r requirements.txt

test:
	pytest tests/ -v --cov=src --cov-report=html
	behave features/

lint:
	ruff check src/ tests/ features/
	mypy src/

format:
	black src/ tests/ features/
	ruff check --fix src/ tests/ features/

PYTHON := $(shell test -d venv && echo venv/bin/python || echo python)
PIP := $(shell test -d venv && echo venv/bin/pip || echo pip)

install-dev: install
	$(PIP) install black ruff mypy pytest-cov

install:
	$(PIP) install -r requirements.txt

migrate:
	$(PYTHON) -m alembic revision --autogenerate -m "$(msg)"

upgrade:
	$(PYTHON) -m alembic upgrade head

downgrade:
	$(PYTHON) -m alembic downgrade -1

run:
	$(PYTHON) -m uvicorn manage:app --reload --host 0.0.0.0 --port 8000

docker-up:
	docker-compose up -d

docker-down:
	docker-compose down

clean:
	find . -type d -name __pycache__ -exec rm -r {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	rm -rf .pytest_cache .coverage htmlcov

