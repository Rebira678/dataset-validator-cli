# Dataset Validator CLI

A lightweight command-line tool for validating CSV datasets used in AI/ML pipelines.

It checks:
- Schema consistency
- Missing values
- Duplicate rows
- Numeric range violations

---

## Installation

Create a virtual environment (recommended):

python -m venv venv  
source venv/bin/activate  

Install dependencies:

pip install -r requirements.txt  

---

## Running Tests (Locally)

python -m pytest -v  

---

## CLI Usage

Basic validation:

python src/cli.py data.csv  

Strict mode (fails with exit code 1 if issues are detected):

python src/cli.py data.csv --strict  

Example Output:

{
    "schema_valid": true,
    "missing_columns": [],
    "missing_values": 1,
    "duplicate_rows": 1
}

---

## Run with Docker

Build the image:

docker build -t dataset-validator .

Run test suite inside container:

docker run --rm dataset-validator