# PrintHouse-26

## Project
Printing Order Management System.
DevOps independent work No. 15, Variant 26.

## Technologies
- Python 3.12
- FastAPI
- PostgreSQL 16
- Docker and Docker Compose
- GitHub Actions
- Pytest and Ruff

## Architecture
Client -> FastAPI -> PostgreSQL -> Docker Volume

## Start
cp .env.example .env
docker compose up -d --build

## API
http://localhost:8026/docs

## Health check
http://localhost:8026/health

## Tests
docker compose exec web python -m pytest -v -p no:cacheprovider

## Linting
docker compose exec web ruff check --no-cache app tests
