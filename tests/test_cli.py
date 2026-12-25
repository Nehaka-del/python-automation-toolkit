import unittest
import sys
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory


class TestToolkitCLI(unittest.TestCase):

    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, "-m", "tools", *args],
            capture_output=True,
            text=True
        )

    def test_help(self):
        result = self.run_cli("--help")

        self.assertEqual(result.returncode, 0)
        self.assertIn("PYTHON AUTOMATION TOOLKIT", result.stdout)

    def test_unknown_command(self):
        result = self.run_cli("unknown")

        self.assertEqual(result.returncode, 2)
        self.assertIn("Unknown command", result.stderr)

    def test_inventory_command(self):
        with TemporaryDirectory() as folder:
            (Path(folder) / "sample.txt").write_text("Hello")

            result = self.run_cli("inventory", folder)

            self.assertEqual(result.returncode, 0)
            self.assertIn("Total files: 1", result.stdout)

    def test_duplicate_command(self):
        with TemporaryDirectory() as folder:
            path = Path(folder)

            (path / "a.txt").write_text("Same")
            (path / "b.txt").write_text("Same")

            result = self.run_cli("duplicates", folder)

            self.assertEqual(result.returncode, 0)
            self.assertIn("Duplicate groups: 1", result.stdout)


if __name__ == "__main__":
    unittest.main()
