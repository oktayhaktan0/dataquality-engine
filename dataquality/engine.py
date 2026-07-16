from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Iterable, Mapping, Sequence


@dataclass(frozen=True)
class CheckResult:
    check: str
    column: str
    passed: bool
    failures: int
    message: str


@dataclass(frozen=True)
class QualityReport:
    rows: int
    passed: bool
    results: tuple[CheckResult, ...]

    def to_dict(self) -> dict[str, object]:
        return {"rows": self.rows, "passed": self.passed, "results": [asdict(item) for item in self.results]}


def _values(rows: Sequence[Mapping[str, str]], column: str) -> list[str]:
    return [row.get(column, "").strip() for row in rows]


def evaluate_rows(rows: Iterable[Mapping[str, str]], rules: Sequence[Mapping[str, object]]) -> QualityReport:
    materialized = list(rows)
    results: list[CheckResult] = []

    for rule in rules:
        check = str(rule.get("check", ""))
        column = str(rule.get("column", ""))
        values = _values(materialized, column)

        if check == "not_null":
            failures = sum(not value for value in values)
            message = f"{failures} empty value(s)"
        elif check == "unique":
            populated = [value for value in values if value]
            failures = len(populated) - len(set(populated))
            message = f"{failures} duplicate value(s)"
        elif check in {"min", "max"}:
            threshold = float(rule["value"])
            invalid = 0
            for value in values:
                try:
                    number = float(value)
                    invalid += int(number < threshold if check == "min" else number > threshold)
                except ValueError:
                    invalid += 1
            failures = invalid
            operator = "below" if check == "min" else "above"
            message = f"{failures} value(s) {operator} {threshold:g} or non-numeric"
        elif check == "allowed":
            allowed = {str(value) for value in rule.get("values", [])}  # type: ignore[arg-type]
            failures = sum(value not in allowed for value in values)
            message = f"{failures} value(s) outside the allowed set"
        else:
            raise ValueError(f"Unsupported check: {check}")

        results.append(CheckResult(check=check, column=column, passed=failures == 0, failures=failures, message=message))

    return QualityReport(rows=len(materialized), passed=all(item.passed for item in results), results=tuple(results))
