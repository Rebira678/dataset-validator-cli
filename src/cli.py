import argparse
import json
import sys
from validator import load_csv, generate_report


def main():
    parser = argparse.ArgumentParser(description="Dataset Validator")
    parser.add_argument("file", help="Path to CSV file")
    parser.add_argument("--strict", action="store_true",
                        help="Fail if dataset has issues")
    args = parser.parse_args()

    expected_columns = ["id", "name", "age"]

    data = load_csv(args.file)
    report = generate_report(data, expected_columns)

    print(json.dumps(report, indent=4))

    if args.strict:
        if (
            not report["schema_valid"]
            or report["missing_values"] > 0
            or report["duplicate_rows"] > 0
        ):
            sys.exit(1)


if __name__ == "__main__":
    main()