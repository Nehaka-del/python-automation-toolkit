from pathlib import Path
from collections import defaultdict
import argparse


def scan_folder(folder):
    summary = defaultdict(
        lambda: {"count": 0, "size": 0}
    )

    for file in Path(folder).iterdir():
        if file.is_file():
            extension = file.suffix.lower() or "No extension"
            summary[extension]["count"] += 1
            summary[extension]["size"] += file.stat().st_size

    return summary


def main():
    parser = argparse.ArgumentParser(
        description="Analyze files in a folder"
    )

    parser.add_argument("folder")
    args = parser.parse_args()

    folder = Path(args.folder)

    if not folder.is_dir():
        parser.error("Please provide a valid folder")

    summary = scan_folder(folder)

    print(f"{'Extension':<20}{'Files':>8}{'Size (KB)':>15}")
    print("-" * 43)

    total_files = 0
    total_size = 0

    for extension, data in sorted(summary.items()):
        size_kb = data["size"] / 1024

        print(
            f"{extension:<20}"
            f"{data['count']:>8}"
            f"{size_kb:>15.2f}"
        )

        total_files += data["count"]
        total_size += data["size"]

    print("-" * 43)
    print(f"Total files: {total_files}")
    print(f"Total size: {total_size / 1024:.2f} KB")


if __name__ == "__main__":
    main()
