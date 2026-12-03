#!/usr/bin/env python3
"""De-duplicate and cross-tab a manually coded public-report corpus; no prevalence claims."""
import csv
import json
import sys
from collections import Counter
from pathlib import Path

REQUIRED = {"report_id", "source_url", "brand", "model", "symptom", "temperature_C", "battery_type",
            "battery_state", "door_state", "measured_value", "value_unit", "observed_failure", "source_class"}
UNKNOWN = {"", "unknown", "未报告", "未找到", "不明", "NA", "N/A"}


def analyze(path: Path) -> dict:
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        columns = set(reader.fieldnames or [])
        rows = list(reader)
    if REQUIRED - columns:
        raise ValueError("missing columns: " + ", ".join(sorted(REQUIRED - columns)))
    unique = {}
    duplicates = 0
    for row in rows:
        key = (row["source_url"].strip().rstrip("/").lower(), row["report_id"].strip().lower())
        if key in unique:
            duplicates += 1
            continue
        unique[key] = row
    rows = list(unique.values())
    cross = Counter()
    for row in rows:
        key = tuple((row[k].strip() or "未报告") for k in ("brand", "symptom", "temperature_C", "battery_type", "battery_state", "door_state"))
        cross[" | ".join(key)] += 1
    numeric = []
    for row in rows:
        value = row["measured_value"].strip()
        if value and value not in UNKNOWN and row["observed_failure"].strip() not in UNKNOWN:
            try:
                numeric.append((float(value), row["value_unit"].strip(), row["observed_failure"].strip()))
            except ValueError:
                pass
    values_by_unit = {}
    for unit in sorted({unit for _, unit, _ in numeric}):
        values = [value for value, u, _ in numeric if u == unit]
        values_by_unit[unit] = {"min": min(values), "max": max(values), "n": len(values),
                                "failure_linked_n": sum(1 for _, u, failure in numeric if u == unit and failure not in UNKNOWN)}
    return {"raw_rows": len(rows) + duplicates, "unique_rows": len(rows), "duplicates_removed": duplicates,
            "sample_denominator": len(rows), "cross_tab_counts_only": dict(sorted(cross.items())),
            "numeric_min_max_with_failure": values_by_unit,
            "interpretation": "Descriptive counts in the collected corpus only; not product-population failure rates."}


def main(argv=None):
    if argv is None or len(argv) != 2:
        print("usage: analyze_reports.py coded_reports.csv", file=sys.stderr)
        return 2
    print(json.dumps(analyze(Path(argv[1])), indent=2, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
