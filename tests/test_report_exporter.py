import unittest
import csv
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from tools.report_exporter import export_reports


class TestReportExporter(unittest.TestCase):

    def test_csv_report(self):
        with TemporaryDirectory() as folder:
            source = Path(folder) / "source"
            source.mkdir()

            (source / "a.txt").write_text("Hello")

            csv_path, _ = export_reports(
                source, Path(folder) / "reports"
            )

            with csv_path.open(encoding="utf-8") as file:
                rows = list(csv.DictReader(file))

            self.assertEqual(rows[0]["extension"], ".txt")
            self.assertEqual(rows[0]["count"], "1")

    def test_json_report(self):
        with TemporaryDirectory() as folder:
            source = Path(folder) / "source"
            source.mkdir()

            (source / "a.txt").write_bytes(b"Hello")

            _, json_path = export_reports(
                source, Path(folder) / "reports"
            )

            report = json.loads(
                json_path.read_text(encoding="utf-8")
            )

            self.assertEqual(report["total_files"], 1)
            self.assertEqual(report["total_bytes"], 5)

    def test_empty_folder(self):
        with TemporaryDirectory() as folder:
            source = Path(folder) / "source"
            source.mkdir()

            _, json_path = export_reports(
                source, Path(folder) / "reports"
            )

            report = json.loads(
                json_path.read_text(encoding="utf-8")
            )

            self.assertEqual(report["total_files"], 0)
            self.assertEqual(report["file_types"], [])


if __name__ == "__main__":
    unittest.main()
