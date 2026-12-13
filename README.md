# Ecobici pipeline

End-to-end data pipeline on Ecobici (Mexico City bike-share) data.

## Stack
- **In place:** Python 3.12 with [uv](https://docs.astral.sh/uv/), ruff, mypy, pytest, pre-commit, GitHub Actions CI
- **Planned:** dlt (ingestion), DuckDB/MotherDuck (warehouse), dbt core (transformation)

## Data
- Ecobici GBFS feed: `station_status`, `station_information`

## Layout
- `src/ecobici/ingestion/`: ingestion code
- `transform/`: dbt project
- `tests/`: tests
- `.github/workflows/`: CI

## Setup
```bash
uv sync
uv run pre-commit install
uv run pre-commit install --hook-type pre-push
```

## Checks
These run in pre-commit and in CI:
```bash
uv run ruff check
uv run ruff format --check
uv run mypy
uv run pytest
```
