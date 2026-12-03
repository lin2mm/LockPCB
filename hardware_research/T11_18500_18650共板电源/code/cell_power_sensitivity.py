#!/usr/bin/env python3
"""Conditional 1S cell sag and capacitor hold-up arithmetic; not cell qualification."""
from dataclasses import dataclass

@dataclass(frozen=True)
class PowerPoint:
    current_a: float
    resistance_ohm: float
    sag_v: float
    cell_loss_w: float
    load_voltage_v: float


def cell_sag(current_a: float, resistance_ohm: float, open_circuit_v: float) -> PowerPoint:
    if current_a < 0 or resistance_ohm < 0 or open_circuit_v <= 0:
        raise ValueError("current/resistance must be nonnegative; voltage must be positive")
    sag = current_a * resistance_ohm
    return PowerPoint(current_a, resistance_ohm, sag, current_a**2 * resistance_ohm,
                      open_circuit_v - sag)


def capacitor_hold_up(capacitance_f: float, current_a: float, allowed_droop_v: float) -> float:
    """Ideal constant-current interval t=C*deltaV/I; ESR/ESL and leakage excluded."""
    if capacitance_f <= 0 or current_a <= 0 or allowed_droop_v <= 0:
        raise ValueError("capacitance, current and allowed droop must be positive")
    return capacitance_f * allowed_droop_v / current_a


def voltage_margin(open_circuit_v: float, resistance_ohm: float, current_a: float,
                   protected_cutoff_v: float) -> float:
    """Conditional headroom over an explicitly supplied (not inferred) cutoff."""
    if protected_cutoff_v < 0:
        raise ValueError("cutoff cannot be negative")
    return cell_sag(current_a, resistance_ohm, open_circuit_v).load_voltage_v - protected_cutoff_v

if __name__ == "__main__":
    for resistance in (0.038, 0.100):
        for current in (0.3, 2.0, 3.88):
            p = cell_sag(current, resistance, 3.0)
            print(f"R={resistance:.3f}Ω I={current:.2f}A: sag={p.sag_v:.3f}V, loss={p.cell_loss_w:.3f}W, Vload={p.load_voltage_v:.3f}V")
    print(f"220uF, 2A, 0.5V droop: {capacitor_hold_up(220e-6, 2.0, 0.5)*1e6:.1f} us (ideal)")
