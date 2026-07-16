"""Configuration-driven checks for tabular data."""

from .engine import CheckResult, QualityReport, evaluate_rows

__all__ = ["CheckResult", "QualityReport", "evaluate_rows"]
