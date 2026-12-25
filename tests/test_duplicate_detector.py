import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from tools.duplicate_detector import calculate_hash, find_duplicates


class TestDuplicateDetector(unittest.TestCase):

    def test_identical_content(self):
        with TemporaryDirectory() as folder:
            path = Path(folder)

            (path / "a.txt").write_text("Same content")
            (path / "b.txt").write_text("Same content")

            result = find_duplicates(folder)

            self.assertEqual(len(result), 1)
            self.assertEqual(len(result[0]), 2)

    def test_different_content(self):
        with TemporaryDirectory() as folder:
            path = Path(folder)

            (path / "a.txt").write_text("Hello")
            (path / "b.txt").write_text("World")

            self.assertEqual(find_duplicates(folder), [])

    def test_hash_consistency(self):
        with TemporaryDirectory() as folder:
            file = Path(folder) / "sample.txt"
            file.write_text("Python")

            self.assertEqual(
                calculate_hash(file),
                calculate_hash(file)
            )

    def test_empty_directory(self):
        with TemporaryDirectory() as folder:
            self.assertEqual(find_duplicates(folder), [])


if __name__ == "__main__":
    unittest.main()
