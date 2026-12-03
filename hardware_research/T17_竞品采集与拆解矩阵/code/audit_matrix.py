#!/usr/bin/env python3
"""Audit competitor teardown evidence completeness; never infer missing values."""
from __future__ import annotations
import csv
import sys
from pathlib import Path

REQUIRED = {
    "brand", "model_or_series", "FCC_ID", "source_URL", "source_reliability",
    "PCB_layers", "PCB_dimensions_mm", "MCU", "motor_driver", "battery_and_count",
    "run_current_A", "start_or_stall_current_A", "temperature_C", "voltage_V",
    "SOC_percent", "load_condition", "observed_failure", "failure_numeric_relation",
    "manual_teardown_items", "collection_status",
}
MEASUREMENTS = {"run_current_A", "start_or_stall_current_A", "minimum_voltage_V", "BLE_peak_A", "BLE_sleep_A"}
CONDITIONS = {"temperature_C", "voltage_V", "SOC_percent", "load_condition"}


def audit(path: Path) -> dict:
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        fields = set(reader.fieldnames or [])
        missing_columns = sorted(REQUIRED - fields)
        rows = list(reader)
    findings = []
    measured = 0
    for number, row in enumerate(rows, start=2):
        for key in MEASUREMENTS:
            value = (row.get(key) or "").strip()
            if value and value != "未找到":
                measured += 1
                absent = [c for c in CONDITIONS if not (row.get(c) or "").strip() or row[c].strip() == "未找到"]
                if absent:
                    findings.append(f"row {number}: {key} has value but missing conditions: {','.join(sorted(absent))}")
                if not (row.get("source_URL") or "").strip() or (row.get("source_URL") or "").strip() == "未找到":
                    findings.append(f"row {number}: {key} has value but no source_URL")
    return {"rows": len(rows), "missing_columns": missing_columns, "measured_fields": measured,
            "findings": findings, "complete_rows": sum(1 for r in rows if r.get("collection_status", "").startswith("complete"))}


def main(argv=None) -> int:
    path = Path(argv[1]) if argv and len(argv) > 1 else Path(__file__).resolve().parents[1] / "competitor_matrix.csv"
    result = audit(path)
    print(f"rows={result['rows']} measured_fields={result['measured_fields']} complete_rows={result['complete_rows']}")
    if result["missing_columns"]:
        print("missing columns:", ", ".join(result["missing_columns"]))
    for finding in result["findings"]:
        print("ERROR:", finding)
    if not result["rows"] or result["missing_columns"] or result["findings"]:
        return 1
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv))
