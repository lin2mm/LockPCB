#!/usr/bin/env python3
"""Summarize one EVT-A lock actuator trace CSV (no third-party dependencies).

This tool calculates measurements only from columns actually present. It is not a
product pass/fail oracle, does not infer lock state, and never fabricates missing data.

Expected CSV columns are documented in docs/hardware/14-evta-prototype-workpack.md
and docs/hardware/templates/evta-run-template.csv.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import sys
from pathlib import Path
from typing import Dict, List, Optional, Sequence

REQUIRED = ("t_s", "v_bat_V", "i_bat_A", "v_vm_V", "i_motor_A")
OPTIONAL_NUMERIC = (
    "v_motor_V",
    "motor_angle_unwrapped_deg",
    "cylinder_angle_unwrapped_deg",
    "load_force_N",
    "lever_arm_m",
    "force_angle_deg",
    "ambient_C",
    "driver_case_C",
    "motor_case_C",
    "coupling_case_C",
    "key_case_C",
    "cylinder_case_C",
)


def parse_optional(row: Dict[str, str], column: str, line: int) -> Optional[float]:
    raw = row.get(column, "").strip()
    if raw == "":
        return None
    try:
        value = float(raw)
    except ValueError as exc:
        raise ValueError(f"line {line}: invalid {column}={raw!r}") from exc
    if not math.isfinite(value):
        raise ValueError(f"line {line}: {column} must be finite")
    return value


def read_rows(path: Path) -> List[Dict[str, Optional[float]]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        reader = csv.DictReader(stream)
        names = reader.fieldnames or []
        missing = [column for column in REQUIRED if column not in names]
        if missing:
            raise ValueError("missing required columns: " + ", ".join(missing))
        rows: List[Dict[str, Optional[float]]] = []
        for line, raw in enumerate(reader, start=2):
            if not raw or all((value or "").strip() == "" for value in raw.values()):
                continue
            parsed: Dict[str, Optional[float]] = {}
            for column in REQUIRED + OPTIONAL_NUMERIC:
                if column in names:
                    value = parse_optional(raw, column, line)
                    if column in REQUIRED and value is None:
                        raise ValueError(f"line {line}: required {column} is blank")
                    parsed[column] = value
                elif column in REQUIRED:
                    raise ValueError(f"line {line}: missing required column {column}")
            rows.append(parsed)
    if len(rows) < 2:
        raise ValueError("at least two data rows are required to calculate a trace")
    times = [float(row["t_s"]) for row in rows]
    if any(b <= a for a, b in zip(times, times[1:])):
        raise ValueError("t_s must be strictly increasing; split or repair the trace before analysis")
    return rows


def trapezoid_integral(times: Sequence[float], values: Sequence[float]) -> float:
    return sum((values[i] + values[i + 1]) * 0.5 * (times[i + 1] - times[i])
               for i in range(len(times) - 1))


def rms(values: Sequence[float]) -> Optional[float]:
    if not values:
        return None
    return math.sqrt(sum(value * value for value in values) / len(values))


def time_weighted_rms(times: Sequence[float], values: Sequence[float]) -> Optional[float]:
    """RMS assuming values vary linearly between strictly ordered samples."""
    duration = times[-1] - times[0]
    if duration <= 0 or len(times) != len(values):
        return None
    integral = 0.0
    for i in range(len(times) - 1):
        dt = times[i + 1] - times[i]
        x0, x1 = values[i], values[i + 1]
        # Exact integral of square of the linearly interpolated signal.
        integral += dt * (x0 * x0 + x0 * x1 + x1 * x1) / 3.0
    return math.sqrt(integral / duration)


def summarize(rows: Sequence[Dict[str, Optional[float]]], active_threshold_A: float) -> Dict[str, object]:
    times = [float(row["t_s"]) for row in rows]
    v_bat = [float(row["v_bat_V"]) for row in rows]
    i_bat = [float(row["i_bat_A"]) for row in rows]
    v_vm = [float(row["v_vm_V"]) for row in rows]
    i_motor = [float(row["i_motor_A"]) for row in rows]
    active_motor = [value for value in i_motor if abs(value) >= active_threshold_A]

    # Battery current convention in the work pack: positive means discharge.
    battery_power = [v * i for v, i in zip(v_bat, i_bat)]
    discharged_power = [max(power, 0.0) for power in battery_power]
    returned_power = [max(-power, 0.0) for power in battery_power]
    energy_net_j = trapezoid_integral(times, battery_power)
    energy_discharge_j = trapezoid_integral(times, discharged_power)
    energy_return_j = trapezoid_integral(times, returned_power)

    result: Dict[str, object] = {
        "row_count": len(rows),
        "duration_s": times[-1] - times[0],
        "battery_voltage_min_V": min(v_bat),
        "vm_voltage_min_V": min(v_vm),
        "battery_current_peak_abs_A": max(abs(value) for value in i_bat),
        "motor_current_peak_abs_A": max(abs(value) for value in i_motor),
        "battery_current_rms_A": time_weighted_rms(times, i_bat),
        "motor_current_rms_time_weighted_A": time_weighted_rms(times, i_motor),
        "motor_current_rms_active_samples_A": rms(active_motor),
        "motor_active_threshold_A": active_threshold_A,
        "sample_interval_min_s": min(b - a for a, b in zip(times, times[1:])),
        "sample_interval_max_s": max(b - a for a, b in zip(times, times[1:])),
        "active_rms_method": "sample-weighted; use uniformly sampled trace or interpret as indicative only",
        "battery_energy_net_Wh": energy_net_j / 3600.0,
        "battery_energy_discharge_Wh": energy_discharge_j / 3600.0,
        "battery_energy_returned_Wh": energy_return_j / 3600.0,
    }

    for angle_column, prefix in (
        ("motor_angle_unwrapped_deg", "motor"),
        ("cylinder_angle_unwrapped_deg", "cylinder"),
    ):
        angles = [row.get(angle_column) for row in rows]
        present = [float(value) for value in angles if value is not None]
        if len(present) >= 2:
            result[f"{prefix}_angle_net_deg"] = present[-1] - present[0]
            result[f"{prefix}_angle_travel_deg"] = sum(abs(b - a) for a, b in zip(present, present[1:]))
        else:
            result[f"{prefix}_angle_net_deg"] = None
            result[f"{prefix}_angle_travel_deg"] = None

    torque_values: List[float] = []
    torque_rows_skipped = 0
    for row in rows:
        force, arm = row.get("load_force_N"), row.get("lever_arm_m")
        theta_deg = row.get("force_angle_deg")
        if force is None and arm is None and theta_deg is None:
            continue
        if force is None or arm is None:
            torque_rows_skipped += 1
            continue
        theta = math.radians(theta_deg if theta_deg is not None else 90.0)
        torque_values.append(abs(force * arm * math.sin(theta)))
    result["torque_peak_Nm"] = max(torque_values) if torque_values else None
    result["torque_rows_missing_force_or_arm"] = torque_rows_skipped

    for column in (
        "ambient_C",
        "driver_case_C",
        "motor_case_C",
        "coupling_case_C",
        "key_case_C",
        "cylinder_case_C",
    ):
        values = [float(row[column]) for row in rows if row.get(column) is not None]
        result[f"{column}_max"] = max(values) if values else None
    return result


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace_csv", type=Path, help="raw CSV trace, one test window per file")
    parser.add_argument("--active-threshold-a", type=float, default=0.05,
                        help="absolute motor current threshold for active-sample RMS (default: 0.05 A)")
    parser.add_argument("--output", type=Path, help="write JSON summary to this path; default stdout")
    args = parser.parse_args(argv)
    if not math.isfinite(args.active_threshold_a) or args.active_threshold_a < 0:
        parser.error("--active-threshold-a must be finite and >= 0")
    try:
        rows = read_rows(args.trace_csv)
        summary = summarize(rows, args.active_threshold_a)
        text = json.dumps(summary, indent=2, ensure_ascii=False, allow_nan=False) + "\n"
        if args.output:
            args.output.write_text(text, encoding="utf-8")
        else:
            sys.stdout.write(text)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
