# Python Automation Toolkit

A collection of practical Python automation tools and command-line utilities.

## Available Tools

### File Inventory CLI

Analyzes a directory and summarizes file counts and storage usage by extension.

## Features

- Directory analysis
- File extension classification
- Storage usage calculation
- Command-line arguments
- Read-only operation

## Usage

Run the following command from the repository root:

python -m tools.file_inventory .

## Development Roadmap

- [x] File Inventory CLI
- [x] Automated unit testing
- [ ] Duplicate file detection
- [x] CSV report generation
- [x] JSON report generation
- [x] Recursive directory scanning
- [x] Log file analyzer
- [x] GitHub Actions integration

## Requirements

Python 3.10 or later.

No external packages required.

## Author

Neha K A
https://github.com/Nehaka-del

## Duplicate File Detector

Identifies duplicate files based on SHA-256 content hashing.

### Usage

python -m tools.duplicate_detector demo_duplicates

### Features

- Content-based duplicate detection
- SHA-256 hashing
- Memory-efficient chunked file reading
- Duplicate file grouping
- Redundant storage estimation
- Read-only operation





## Authentication Log Analyzer

A defensive cybersecurity utility that analyzes CSV authentication logs.

Features:
- Successful and failed login counts
- IP address validation
- Configurable failed-login thresholds
- Identification of records requiring manual review

Usage:

python -m tools.log_analyzer demo_logs/auth_logs.csv --threshold 3

## Unified Command-Line Interface

Run all toolkit utilities through a single CLI.

| Command | Purpose |
|---|---|
| python -m tools | Display help |
| python -m tools inventory . | Analyze files |
| python -m tools duplicates demo_duplicates | Find duplicates |
| python -m tools report demo_duplicates | Generate reports |
| python -m tools logs demo_logs/auth_logs.csv | Analyze login logs |

Use --help after a tool command to view its available arguments.
