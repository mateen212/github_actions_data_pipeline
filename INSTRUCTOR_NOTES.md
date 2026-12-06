# Instructor Notes — GitHub Actions Automated Testing

## Objective
Build a small Python ETL pipeline and configure GitHub Actions to run tests automatically whenever code is pushed or a pull request is opened.

## Key concepts
- **Git:** Version control tool that tracks code changes.
- **GitHub:** Hosts the Git repository online.
- **pytest:** Python testing framework.
- **GitHub Actions:** GitHub's automation/CI service.
- **Workflow:** YAML file describing automated jobs and steps.
- **Runner:** Temporary machine that executes workflow steps.
- **CI (Continuous Integration):** Automatically checks code changes by building/testing them frequently.
- **CD (Continuous Delivery/Deployment):** Automates preparing or releasing tested software. This exercise practices CI, not deployment.

## ETL code
- Extract: `extract()` returns sample sales records.
- Transform: `transform()` cleans customer names, converts amount strings to floats, and skips invalid or negative amounts.
- Load: `load()` produces a summary. It returns data rather than connecting to a real database, keeping this exercise free and simple.

## Workflow explanation
File: `.github/workflows/tests.yml`

- `name`: Human-readable workflow name.
- `on`: Triggers the workflow on `push` and `pull_request`.
- `jobs`: Collection of jobs to execute.
- `runs-on: ubuntu-latest`: GitHub-hosted Linux runner.
- `steps`: Ordered tasks inside the job.
- `actions/checkout`: Downloads the repository code into the runner.
- `actions/setup-python`: Installs/selects Python 3.12.
- `pip install`: Installs project test dependency.
- `pytest -v`: Executes tests and prints detailed results.

## How to explain it
"When I push a change to my GitHub repository, GitHub Actions starts a workflow on a temporary Ubuntu runner. The runner checks out my code, sets up Python, installs pytest, and runs the tests. If a test fails, the workflow is marked as failed, so I can catch problems before merging or releasing the code."

## Important limitation
This project demonstrates Continuous Integration (CI) through automated tests. It does not deploy an application, use AWS, or run a production ETL pipeline.
