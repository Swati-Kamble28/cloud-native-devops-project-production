.PHONY: install test run build up down fmt

install:
	python -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt

test:
	. .venv/bin/activate && pytest -v --cov=app --cov-report=term-missing

run:
	python app/main.py

build:
	docker build -t cloud-native-devops-project:latest .

up:
	docker compose up -d --build

down:
	docker compose down

fmt:
	. .venv/bin/activate && black app/ tests/
