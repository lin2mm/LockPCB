#!/usr/bin/env python3
"""Estimate annual charge use from explicit duty-cycle assumptions; not measured life."""
from dataclasses import dataclass

@dataclass(frozen=True)
class EnergyBudget:
    motor_mAh_year: float
    standby_mAh_year: float
    total_mAh_year: float


def annual_budget(motor_current_a: float, seconds_per_actuation: float, actuations_per_day: float,
                  standby_current_a: float, days_per_year: float = 365.0) -> EnergyBudget:
    values = (motor_current_a, seconds_per_actuation, actuations_per_day, standby_current_a, days_per_year)
    if any(v < 0 for v in values):
        raise ValueError("currents, times, counts and days must be nonnegative")
    motor = motor_current_a * seconds_per_actuation * actuations_per_day * days_per_year * 1000 / 3600
    standby = standby_current_a * 24 * days_per_year * 1000
    return EnergyBudget(motor, standby, motor + standby)
