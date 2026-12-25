import sys
import subprocess


COMMANDS = {
    "inventory": "tools.file_inventory",
    "duplicates": "tools.duplicate_detector",
    "report": "tools.report_exporter",
    "logs": "tools.log_analyzer"
}


def show_help():
    print("=" * 48)
    print("       PYTHON AUTOMATION TOOLKIT")
    print("=" * 48)
    print("Available commands:")
    print("  inventory   Analyze directory contents")
    print("  duplicates  Identify duplicate files")
    print("  report      Generate CSV and JSON reports")
    print("  logs        Analyze authentication logs")
    print()
    print("Usage: python -m tools <command> [arguments]")
    print("Example: python -m tools inventory .")
    print("Tool help: python -m tools inventory --help")


def main(argv=None):
    if argv is None:
        argv = sys.argv[1:]

    if not argv or argv[0] in ("-h", "--help"):
        show_help()
        return 0

    command = argv[0]

    if command not in COMMANDS:
        print(f"Unknown command: {command}", file=sys.stderr)
        show_help()
        return 2

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            COMMANDS[command],
            *argv[1:]
        ],
        check=False
    )

    return result.returncode


if __name__ == "__main__":
    sys.exit(main())
