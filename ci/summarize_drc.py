#!/usr/bin/env python3
"""Summarize KiCad DRC report rule IDs for review; never grants fabrication approval."""
from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: summarize_drc.py REPORT.rpt", file=sys.stderr)
        return 2
    path = Path(sys.argv[1])
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"FAIL: cannot read DRC report {path}: {exc}")
        return 1
    rule_ids = re.findall(r"^\[([^\]]+)\]:", text, flags=re.MULTILINE)
    counts = Counter(rule_ids)
    total_match = re.search(r"Found\s+(\d+)\s+violations", text, flags=re.IGNORECASE)
    unconnected_match = re.search(r"Found\s+(\d+)\s+unconnected items", text, flags=re.IGNORECASE)
    print(f"DRC report parsed: {len(rule_ids)} rule entries")
    if total_match:
        print(f"Reported violations: {total_match.group(1)}")
    if unconnected_match:
        print(f"Unconnected items: {unconnected_match.group(1)}")
    for rule, count in sorted(counts.items()):
        print(f"  {rule}: {count}")
    if not rule_ids and not total_match:
        print("FAIL: no recognizable DRC findings or summary in report")
        return 1
    print("Review required: DRC summary is diagnostic only; unrouted nets and mechanical checks remain release blockers.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
