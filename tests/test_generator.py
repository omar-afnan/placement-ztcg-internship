
import json
import unittest
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from scripts.generate_logs import generate_logs, OUTPUT_FILE


class TestSyntheticLogGenerator(unittest.TestCase):

    def test_generates_100_events(self):
        generate_logs(100)

        with OUTPUT_FILE.open(encoding="utf-8") as file:
            events = [json.loads(line) for line in file]

        self.assertEqual(len(events), 100)

    def test_events_have_required_fields(self):
        generate_logs(10)

        with OUTPUT_FILE.open(encoding="utf-8") as file:
            event = json.loads(file.readline())

        required_fields = {
            "timestamp",
            "event_type",
            "username",
            "source_ip",
            "endpoint",
            "status_code",
            "severity"
        }

        self.assertTrue(required_fields.issubset(event.keys()))

    def test_event_types_are_valid(self):
        generate_logs(100)

        with OUTPUT_FILE.open(encoding="utf-8") as file:
            events = [json.loads(line) for line in file]

        allowed_types = {
            "api_request",
            "authentication_failure",
            "idor_probe"
        }

        for event in events:
            self.assertIn(event["event_type"], allowed_types)


if __name__ == "__main__":
    unittest.main()
