"""Verify offline policy and event routing."""

from pathlib import Path
import subprocess
import sys
import unittest

from ec2_instance_check import is_allowed
from event_router import route_event


class ProjectTests(unittest.TestCase):
    def test_allowlist(self):
        self.assertTrue(is_allowed("t2.micro"))
        self.assertFalse(is_allowed("m5.large"))

    def test_cli(self):
        script = Path(__file__).with_name("ec2_instance_check.py")
        for args, status, expected in [
            (["t2.micro"], 0, "PLAN ONLY"),
            ([" T2.MICRO "], 0, "PLAN ONLY"),
            (["m5.large"], 1, "Rejected"),
            ([], 2, "Usage"),
            (["t2.micro", "extra"], 2, "Usage"),
        ]:
            with self.subTest(args=args):
                result = subprocess.run(
                    [sys.executable, str(script), *args],
                    text=True, capture_output=True, timeout=5,
                )
                self.assertEqual(result.returncode, status)
                self.assertIn(expected, result.stdout + result.stderr)

    def test_deploy(self):
        self.assertEqual(route_event(
            {"action": "deploy", "service": "api", "environment": "dev"}),
            "PLAN: deploy api to dev")

    def test_unsupported_environment(self):
        self.assertEqual(route_event(
            {"action": "deploy", "service": "api", "environment": "qa"}),
            "Reject: unsupported environment")

    def test_malformed_event(self):
        for value in [None, {}, {"action": "status", "service": 42}]:
            with self.subTest(value=value):
                self.assertEqual(route_event(value), "Reject: unsupported event")

    def test_status_and_empty_service(self):
        self.assertEqual(route_event({"action": "status", "service": "api"}),
                         "PLAN: check status of api")
        self.assertEqual(route_event({"action": "status", "service": " "}),
                         "Reject: empty service")


if __name__ == "__main__":
    unittest.main()
