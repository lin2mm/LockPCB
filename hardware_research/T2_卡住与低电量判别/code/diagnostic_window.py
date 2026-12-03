#!/usr/bin/env python3
"""Candidate jam/low-voltage classifier for synchronized current/voltage/motion samples."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Diagnosis:
    low_voltage: bool
    high_current: bool
    no_motion: bool
    jam_candidate: bool
    label: str


def diagnose(voltage_v, current_a, motion_delta, *, v_min_v, i_stall_a,
              motion_min, required_consecutive=5):
    arrays = (voltage_v, current_a, motion_delta)
    if not arrays[0] or len({len(x) for x in arrays}) != 1:
        raise ValueError("equal non-empty synchronized sample arrays required")
    if required_consecutive < 1 or min(v_min_v, i_stall_a) <= 0 or motion_min < 0:
        raise ValueError("invalid threshold/window")
    low = min(voltage_v) < v_min_v
    high_flags = [i >= i_stall_a for i in current_a]
    still_flags = [abs(m) <= motion_min for m in motion_delta]
    streak = max_streak([a and b for a,b in zip(high_flags, still_flags)])
    jam = streak >= required_consecutive
    high = any(high_flags)
    still = any(still_flags)
    label = "low_voltage_and_jam_candidate" if low and jam else (
        "low_voltage" if low else "jam_candidate" if jam else "no_fault_threshold_met")
    return Diagnosis(low, high, still, jam, label)


def max_streak(values):
    best = run = 0
    for value in values:
        run = run + 1 if value else 0
        best = max(best, run)
    return best
