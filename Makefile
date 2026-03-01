.PHONY: install dev-backend dev-frontend dev build test lint clean docker-up docker-down

install:
	pip install -r requirements.txt
	cd frontend && npm install

dev-backend:
	uvicorn backend.api.main:app --reload --port 8000

dev-frontend:
	cd frontend && npm run dev

dev:
	@echo "Run 'make dev-backend' and 'make dev-frontend' in separate terminals"

build:
	cd frontend && npm run build

test:
	python -m pytest tests/ -v

lint:
	cd frontend && npm run lint

clean:
	rm -rf frontend/dist frontend/node_modules __pycache__ .pytest_cache

docker-up:
	docker compose up --build -d

docker-down:
	docker compose down
