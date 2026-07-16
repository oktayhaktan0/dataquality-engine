from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
from typing import Sequence

from .engine import evaluate_rows


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Validate CSV data with declarative JSON rules.")
    parser.add_argument("csv_file", type=Path)
    parser.add_argument("rules_file", type=Path)
    parser.add_argument("--format", choices=("text", "json"), default="text")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    with args.csv_file.open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    rules = json.loads(args.rules_file.read_text(encoding="utf-8"))
    if not isinstance(rules, list):
        raise ValueError("Rules file must contain a JSON array.")

    report = evaluate_rows(rows, rules)
    if args.format == "json":
        print(json.dumps(report.to_dict(), indent=2))
    else:
        print(f"{'PASS' if report.passed else 'FAIL'} — {report.rows} row(s), {len(report.results)} check(s)")
        for result in report.results:
            print(f"{'✓' if result.passed else '✗'} {result.column}.{result.check}: {result.message}")
    return 0 if report.passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
