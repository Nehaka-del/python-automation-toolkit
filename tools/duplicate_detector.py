import hashlib
import argparse
from pathlib import Path
from collections import defaultdict


def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        while chunk := file.read(65536):
            sha256.update(chunk)

    return sha256.hexdigest()


def find_duplicates(folder):
    hashes = defaultdict(list)

    for file in Path(folder).iterdir():
        if file.is_file():
            hashes[calculate_hash(file)].append(file)

    return [
        files for files in hashes.values()
        if len(files) > 1
    ]


def main():
    parser = argparse.ArgumentParser(
        description="Find duplicate files using SHA-256"
    )

    parser.add_argument("folder")
    args = parser.parse_args()

    folder = Path(args.folder)

    if not folder.is_dir():
        parser.error("Please provide a valid folder")

    duplicates = find_duplicates(folder)

    if not duplicates:
        print("No duplicate files found.")
        return

    total_wasted = 0

    for index, group in enumerate(duplicates, 1):
        print(f"\nDuplicate Group {index}:")

        for file in group:
            print(f"  {file.name}")

        total_wasted += (
            group[0].stat().st_size * (len(group) - 1)
        )

    print(f"\nDuplicate groups: {len(duplicates)}")
    print(f"Potential redundant storage: {total_wasted} bytes")


if __name__ == "__main__":
    main()
