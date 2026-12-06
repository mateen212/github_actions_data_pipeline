# GitHub Actions Data Pipeline Practice

A small Python ETL example used to learn automated testing with GitHub Actions.

## What it does

- Extracts three sample sales records.
- Transforms amounts into numbers, cleans customer names, and skips invalid/negative amounts.
- Loads a summary containing record count and total sales.

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python pipeline.py
pytest -v
```

Expected pipeline output:

```text
{'record_count': 2, 'total_sales': 200.5}
```

## GitHub Actions

The workflow is in `.github/workflows/tests.yml`. It runs on every push and pull request:
1. Checks out the repository.
2. Sets up Python 3.12.
3. Installs pytest.
4. Runs the tests.

No AWS credentials or paid services are required.
