"""Standard-library tests for the deployment simulator."""

import unittest
from deployment_readiness import classify, evaluate, utilization


class ReadinessTests(unittest.TestCase):
    def setUp(self):
        self.server = dict(
            name="web01", environment="dev", used_gib=75, total_gib=100,
            tests_passed=True, scan_passed=True, maintenance=False,
            ports={80, 443},
        )

    def test_usage(self):
        self.assertEqual(utilization(75, 100), 75.0)

    def test_invalid_capacity(self):
        for used, total in [(10, 0), (-1, 100), (101, 100), (float("nan"), 100)]:
            with self.subTest(used=used, total=total):
                with self.assertRaises(ValueError):
                    utilization(used, total)

    def test_thresholds(self):
        self.assertEqual(classify(79.9), "NORMAL")
        self.assertEqual(classify(80), "WARNING")
        self.assertEqual(classify(90), "CRITICAL")

    def test_ready(self):
        self.assertEqual(evaluate(self.server), (75.0, "NORMAL", True, []))

    def test_failed_checks(self):
        for updates in [
            {"tests_passed": False},
            {"scan_passed": False},
            {"maintenance": True},
            {"environment": "qa"},
            {"used_gib": 90},
            {"ports": {80}},
        ]:
            with self.subTest(updates=updates):
                self.assertFalse(evaluate(self.server | updates)[2])

    def test_missing_port(self):
        self.assertEqual(evaluate(self.server | {"ports": {80}})[3], [443])


if __name__ == "__main__":
    unittest.main()
