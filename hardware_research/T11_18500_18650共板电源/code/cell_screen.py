#!/usr/bin/env python3
"""Screen a specific battery against an assumed motor pulse; not a cell approval."""
from dataclasses import dataclass

@dataclass(frozen=True)
class CellScreen:
    pulse_current_a: float
    specified_max_discharge_a: float
    margin_a: float
    numerical_headroom_pass: bool
    rating_definition_verified: bool
    decision: str


def screen_pulse(pulse_current_a: float, max_discharge_a: float, *, rating_definition_verified: bool = False) -> CellScreen:
    if pulse_current_a < 0 or max_discharge_a <= 0:
        raise ValueError("pulse must be nonnegative and specified current must be positive")
    margin = max_discharge_a - pulse_current_a
    meets = pulse_current_a <= max_discharge_a
    decision = "candidate only; verify pulse duration, temperature, SOC, DCIR, protection and contacts"
    if not meets:
        decision = "fails numeric screen; do not use without a valid manufacturer rating"
    elif not rating_definition_verified:
        decision = "not approved: published max current lacks verified duration/thermal definition"
    else:
        decision = "numeric screen only; still requires system and protection validation"
    return CellScreen(pulse_current_a, max_discharge_a, margin, meets, rating_definition_verified, decision)
