import unittest

from dataquality.engine import evaluate_rows


class QualityEngineTests(unittest.TestCase):
    def setUp(self) -> None:
        self.rows = [
            {"id": "1", "country": "TR", "score": "91"},
            {"id": "2", "country": "DE", "score": "72"},
            {"id": "2", "country": "XX", "score": "bad"},
        ]

    def test_reports_multiple_rule_failures(self) -> None:
        report = evaluate_rows(self.rows, [
            {"check": "unique", "column": "id"},
            {"check": "allowed", "column": "country", "values": ["TR", "DE"]},
            {"check": "min", "column": "score", "value": 70},
        ])
        self.assertFalse(report.passed)
        self.assertEqual([item.failures for item in report.results], [1, 1, 1])

    def test_clean_dataset_passes(self) -> None:
        report = evaluate_rows(self.rows[:2], [
            {"check": "not_null", "column": "id"},
            {"check": "unique", "column": "id"},
            {"check": "max", "column": "score", "value": 100},
        ])
        self.assertTrue(report.passed)

    def test_unknown_check_is_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "Unsupported check"):
            evaluate_rows(self.rows, [{"check": "mystery", "column": "id"}])


if __name__ == "__main__":
    unittest.main()
