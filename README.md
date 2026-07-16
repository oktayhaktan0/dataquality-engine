# DataQuality Engine

[![CI](https://github.com/oktayhaktan0/dataquality-engine/actions/workflows/ci.yml/badge.svg)](https://github.com/oktayhaktan0/dataquality-engine/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

DataQuality Engine is a lightweight Python toolkit for enforcing data contracts in CSV pipelines. Rules live in JSON, reports are deterministic, and failed checks return a non-zero exit code that works naturally in CI, ETL and scheduled jobs.

## Features

- Declarative `not_null`, `unique`, `min`, `max` and `allowed` checks
- Human-readable and machine-readable JSON reports
- Zero runtime dependencies
- Importable Python API and command-line interface
- Multi-version test matrix on GitHub Actions

## Quick start

```bash
python -m pip install -e .
dataquality customers.csv rules.json --format json
```

Example rules:

```json
[
  { "check": "not_null", "column": "customer_id" },
  { "check": "unique", "column": "customer_id" },
  { "check": "allowed", "column": "status", "values": ["active", "paused"] },
  { "check": "min", "column": "lifetime_value", "value": 0 }
]
```

## Python API

```python
from dataquality import evaluate_rows

report = evaluate_rows(rows, rules)
print(report.to_dict())
```

## Design principles

The engine favors explainable checks, predictable results and a small operational footprint. It materializes input rows once so every rule evaluates the same dataset and returns per-rule failure counts for observability.

## Development

```bash
python -m unittest discover -s tests -v
```

## License

MIT © [Oktay Haktan](https://github.com/oktayhaktan0)
