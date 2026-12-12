"""Compare synthetic tracker exports with the original by observation ID."""
import csv
import sys
from decimal import Decimal
from pathlib import Path


def read(name):
    values = {}
    with Path(__file__).with_name(name).open(encoding="utf-8", newline="") as f:
        rows = csv.DictReader(f)
        if rows.fieldnames != ["id", "value"]:
            raise ValueError(f"{name}: expected id,value")
        for row in rows:
            key = row["id"].strip()
            if not key or key in values or None in row or row["value"] is None:
                raise ValueError(f"{name}: invalid row {rows.line_num}")
            raw = row["value"].strip()
            values[key] = Decimal(raw) if raw else None
    return values


def check(name):
    source = read("source.csv")
    export = read(name)
    if not source or source.keys() != export.keys():
        raise ValueError("Expected matching, nonempty sets of IDs")
    changed = [k for k, v in source.items() if v is None and export[k] == 0]
    if changed:
        print("FAIL: blank became zero for " + ", ".join(changed))
        return 1
    print("PASS: no blanks became zero")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 check.py EXPORT.csv")
    sys.exit(check(sys.argv[1]))
