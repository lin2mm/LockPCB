#!/usr/bin/env python3
"""Threshold and shunt-pulse calculations for T7; all outputs are hypothesis checks."""
from dataclasses import dataclass

@dataclass(frozen=True)
class ShuntResult:
    current_a: float
    shunt_ohm: float
    trip_voltage_v: float
    instantaneous_power_w: float
    pulse_energy_j: float
    average_power_w: float


def shunt_result(current_a: float, shunt_ohm: float, pulse_s: float, duty: float = 1.0) -> ShuntResult:
    if current_a < 0 or shunt_ohm <= 0 or pulse_s < 0 or not 0 <= duty <= 1:
        raise ValueError("current >= 0, resistance > 0, pulse >= 0, duty in [0,1] required")
    voltage = current_a * shunt_ohm
    power = current_a * current_a * shunt_ohm
    return ShuntResult(current_a, shunt_ohm, voltage, power, power * pulse_s, power * duty)


def trip_current(threshold_v: float, shunt_ohm: float) -> float:
    if threshold_v <= 0 or shunt_ohm <= 0:
        raise ValueError("threshold and shunt must be positive")
    return threshold_v / shunt_ohm


def bounded_limit(target_a: float, motor_stall_a: float, driver_limit_a: float, cell_pulse_limit_a: float) -> float:
    """Return the tightest numerical ceiling; not a validated safe operating point."""
    values = (target_a, motor_stall_a, driver_limit_a, cell_pulse_limit_a)
    if any(v <= 0 for v in values):
        raise ValueError("all limits must be positive")
    return min(values)
