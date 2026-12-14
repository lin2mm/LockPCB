#!/usr/bin/env python3
"""Fail CI only on ERC errors while preserving warnings for human review."""
from __future__ import annotations

import re
import sys
from pathlib import Path


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: check_erc_report.py REPORT.rpt", file=sys.stderr)
        return 2
    path = Path(sys.argv[1])
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"FAIL: cannot read ERC report {path}: {exc}")
        return 1
    match = re.search(r"ERC messages:\s*\d+\s+Errors\s+(\d+)\s+Warnings\s+(\d+)", text)
    if not match:
        print("FAIL: ERC report is missing the final error/warning count")
        return 1
    errors, warnings = map(int, match.groups())
    print(f"ERC errors: {errors}; warnings for review: {warnings}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
