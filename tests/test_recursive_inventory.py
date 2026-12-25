import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from tools.file_inventory import scan_folder


class TestRecursiveInventory(unittest.TestCase):

    def test_recursive_scan(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)

            (root / "nested").mkdir()
            (root / "a.txt").write_text("Hello")
            (root / "nested" / "b.txt").write_text("World")

            result = scan_folder(root, recursive=True)

            self.assertEqual(result[".txt"]["count"], 2)

    def test_extension_filter(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)

            (root / "a.py").write_text("print(1)")
            (root / "b.txt").write_text("Hello")

            result = scan_folder(root, extensions=["py"])

            self.assertIn(".py", result)
            self.assertNotIn(".txt", result)

    def test_case_insensitive_filter(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)

            (root / "a.TXT").write_text("Hello")

            result = scan_folder(root, extensions=["TXT"])

            self.assertEqual(result[".txt"]["count"], 1)

    def test_recursive_filter(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)

            (root / "nested").mkdir()
            (root / "nested" / "a.py").write_text("print(1)")
            (root / "nested" / "b.txt").write_text("Hello")

            result = scan_folder(
                root,
                recursive=True,
                extensions=["py"]
            )

            self.assertIn(".py", result)
            self.assertNotIn(".txt", result)


if __name__ == "__main__":
    unittest.main()
