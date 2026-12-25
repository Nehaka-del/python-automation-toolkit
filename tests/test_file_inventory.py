import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from tools.file_inventory import scan_folder


class TestFileInventory(unittest.TestCase):

    def test_file_count(self):
        with TemporaryDirectory() as folder:
            path = Path(folder)

            (path / "a.txt").write_text("Hello")
            (path / "b.txt").write_text("World")
            (path / "main.py").write_text("print(1)")

            result = scan_folder(folder)

            self.assertEqual(result[".txt"]["count"], 2)
            self.assertEqual(result[".py"]["count"], 1)

    def test_file_size(self):
        with TemporaryDirectory() as folder:
            path = Path(folder)

            (path / "sample.txt").write_bytes(b"Hello")

            result = scan_folder(folder)

            self.assertEqual(result[".txt"]["size"], 5)

    def test_empty_directory(self):
        with TemporaryDirectory() as folder:
            self.assertEqual(dict(scan_folder(folder)), {})

    def test_ignore_subdirectories(self):
        with TemporaryDirectory() as folder:
            (Path(folder) / "subfolder").mkdir()

            self.assertEqual(dict(scan_folder(folder)), {})


if __name__ == "__main__":
    unittest.main()
