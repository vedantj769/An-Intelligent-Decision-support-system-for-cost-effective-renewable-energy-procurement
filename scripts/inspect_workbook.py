"""Inspect one Excel workbook without modifying it or inferring its schema."""

import argparse
import json
from pathlib import Path
import sys
from zipfile import BadZipFile
from xml.etree.ElementTree import ParseError

from openpyxl import load_workbook


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path, help="Path to the local .xlsx workbook")
    args = parser.parse_args()
    if not args.workbook.is_file() or args.workbook.suffix.lower() != ".xlsx":
        parser.error("workbook must be an existing .xlsx file")

    try:
        workbook = load_workbook(args.workbook, read_only=True, data_only=False)
        try:
            sheets = []
            for sheet in workbook.worksheets:
                rows = [
                    list(row)
                    for row in sheet.iter_rows(
                        min_row=1, max_row=5, min_col=1, max_col=12, values_only=True
                    )
                ]
                sheets.append(
                    {
                        "name": sheet.title,
                        "reported_max_row": sheet.max_row,
                        "reported_max_column": sheet.max_column,
                        "first_5_rows_first_12_columns": rows,
                    }
                )
        finally:
            workbook.close()
    except (OSError, ValueError, KeyError, BadZipFile, ParseError) as exc:
        print(f"ERROR: Could not inspect {args.workbook}: {exc}", file=sys.stderr)
        return 1

    print(json.dumps({"workbook": str(args.workbook), "sheets": sheets}, indent=2, default=str))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
