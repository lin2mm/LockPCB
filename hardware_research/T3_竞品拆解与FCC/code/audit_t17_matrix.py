#!/usr/bin/env python3
"""Quantify field coverage for T3 teardown targets in the T17 competitor ledger."""
import csv
from pathlib import Path

FIELDS = ("PCB_layers", "PCB_dimensions_mm", "PCB_thickness_mm", "MCU", "motor_driver", "regulator_or_PMIC",
          "position_sensor", "antenna_location", "battery_and_count", "run_current_A", "start_or_stall_current_A")
UNKNOWN = {"", "未找到", "未采集", "unknown"}


def coverage(path: Path) -> dict:
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    per_field = {field: sum(1 for r in rows if (r.get(field) or "").strip() not in UNKNOWN) for field in FIELDS}
    return {"target_rows": len(rows), "per_field_documented_counts": per_field,
            "rows_with_all_board_fields": sum(1 for r in rows if all((r.get(k) or "").strip() not in UNKNOWN for k in FIELDS[:8]))}

if __name__ == "__main__":
    matrix = Path(__file__).resolve().parents[2] / "T17_竞品采集与拆解矩阵" / "competitor_matrix.csv"
    print(coverage(matrix))
