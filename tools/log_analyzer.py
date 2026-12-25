import csv
import argparse
from collections import Counter
from ipaddress import ip_address
from pathlib import Path


def analyze_logs(log_file, threshold=3):
    if threshold < 1:
        raise ValueError("Threshold must be positive")

    failed = Counter()
    successful = Counter()
    invalid_records = 0

    with open(log_file, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        if not {"ip", "status"}.issubset(reader.fieldnames or []):
            raise ValueError("CSV must contain ip and status columns")

        for row in reader:
            try:
                ip = str(ip_address(row["ip"].strip()))
                status = row["status"].strip().upper()
            except (ValueError, AttributeError):
                invalid_records += 1
                continue

            if status == "FAILED":
                failed[ip] += 1
            elif status == "SUCCESS":
                successful[ip] += 1
            else:
                invalid_records += 1

    flagged = {
        ip: count
        for ip, count in failed.most_common()
        if count >= threshold
    }

    return {
        "total_failed": sum(failed.values()),
        "total_successful": sum(successful.values()),
        "invalid_records": invalid_records,
        "flagged_ips": flagged
    }


def main():
    parser = argparse.ArgumentParser(
        description="Analyze authentication logs"
    )

    parser.add_argument("log_file")
    parser.add_argument("--threshold", type=int, default=3)

    args = parser.parse_args()

    if not Path(args.log_file).is_file():
        parser.error("Log file does not exist")

    if args.threshold < 1:
        parser.error("Threshold must be positive")

    result = analyze_logs(args.log_file, args.threshold)

    print("\nAUTHENTICATION LOG ANALYSIS")
    print("-" * 40)

    print("Successful logins:", result["total_successful"])
    print("Failed logins:", result["total_failed"])
    print("Invalid records:", result["invalid_records"])

    print("\nIP addresses requiring review:")

    for ip, count in result["flagged_ips"].items():
        print(f"{ip}: {count} failed attempts")

    if not result["flagged_ips"]:
        print("No IP addresses exceeded the threshold.")


if __name__ == "__main__":
    main()
