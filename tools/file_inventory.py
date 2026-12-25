from pathlib import Path
from collections import defaultdict
import argparse


def scan_folder(folder, recursive=False, extensions=None):
    summary = defaultdict(
        lambda: {"count": 0, "size": 0}
    )

    folder = Path(folder)

    if extensions:
        extensions = {
            "." + ext.lower().lstrip(".")
            for ext in extensions
        }

    files = folder.rglob("*") if recursive else folder.iterdir()

    for file in files:
        if not file.is_file():
            continue

        extension = file.suffix.lower() or "No extension"

        if extensions and extension not in extensions:
            continue

        summary[extension]["count"] += 1
        summary[extension]["size"] += file.stat().st_size

    return summary


def main():
    parser = argparse.ArgumentParser(
        description="Analyze files in a folder"
    )

    parser.add_argument("folder")

    parser.add_argument(
        "-r", "--recursive",
        action="store_true",
        help="Scan nested directories"
    )

    parser.add_argument(
        "-e", "--extensions",
        nargs="+",
        help="Filter by file extensions"
    )

    args = parser.parse_args()

    folder = Path(args.folder)

    if not folder.is_dir():
        parser.error("Please provide a valid folder")

    summary = scan_folder(
        folder,
        recursive=args.recursive,
        extensions=args.extensions
    )

    print(f"{'Extension':<20}{'Files':>8}{'Size (KB)':>15}")
    print("-" * 43)

    total_files = 0
    total_size = 0

    for extension, data in sorted(summary.items()):
        print(
            f"{extension:<20}"
            f"{data['count']:>8}"
            f"{data['size'] / 1024:>15.2f}"
        )

        total_files += data["count"]
        total_size += data["size"]

    print("-" * 43)
    print(f"Total files: {total_files}")
    print(f"Total size: {total_size / 1024:.2f} KB")


if __name__ == "__main__":
    main()
