import argparse
import csv
import json
from pathlib import Path
from tools.file_inventory import scan_folder


def export_reports(folder, output_dir):
    summary = scan_folder(folder)

    records = [
        {
            "extension": extension,
            "count": data["count"],
            "size_bytes": data["size"]
        }
        for extension, data in sorted(summary.items())
    ]

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    csv_path = output_dir / "file_inventory.csv"
    json_path = output_dir / "file_inventory.json"

    with csv_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["extension", "count", "size_bytes"]
        )
        writer.writeheader()
        writer.writerows(records)

    report = {
        "total_files": sum(row["count"] for row in records),
        "total_bytes": sum(row["size_bytes"] for row in records),
        "file_types": records
    }

    with json_path.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    return csv_path, json_path


def main():
    parser = argparse.ArgumentParser(
        description="Export file inventory reports"
    )

    parser.add_argument("folder")
    parser.add_argument("--output", default="reports")
    args = parser.parse_args()

    if not Path(args.folder).is_dir():
        parser.error("Please provide a valid folder")

    csv_path, json_path = export_reports(
        args.folder,
        args.output
    )

    print(f"CSV report generated: {csv_path}")
    print(f"JSON report generated: {json_path}")


if __name__ == "__main__":
    main()
