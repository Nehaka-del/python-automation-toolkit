import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from tools.log_analyzer import analyze_logs


class TestLogAnalyzer(unittest.TestCase):

    def test_repeated_failures(self):
        with TemporaryDirectory() as folder:
            log = Path(folder) / "auth.csv"

            log.write_text(
                "ip,status\n"
                "192.0.2.10,FAILED\n"
                "192.0.2.10,FAILED\n"
                "192.0.2.10,FAILED\n"
            )

            result = analyze_logs(log)

            self.assertEqual(result["total_failed"], 3)
            self.assertIn("192.0.2.10", result["flagged_ips"])

    def test_successful_login(self):
        with TemporaryDirectory() as folder:
            log = Path(folder) / "auth.csv"

            log.write_text("ip,status\n192.0.2.10,SUCCESS\n")

            result = analyze_logs(log)

            self.assertEqual(result["total_successful"], 1)
            self.assertEqual(result["flagged_ips"], {})

    def test_invalid_records(self):
        with TemporaryDirectory() as folder:
            log = Path(folder) / "auth.csv"

            log.write_text("ip,status\ninvalid-ip,FAILED\n")

            result = analyze_logs(log)

            self.assertEqual(result["invalid_records"], 1)

    def test_invalid_threshold(self):
        with self.assertRaises(ValueError):
            analyze_logs("unused.csv", threshold=0)


if __name__ == "__main__":
    unittest.main()
