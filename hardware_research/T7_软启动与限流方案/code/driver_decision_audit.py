#!/usr/bin/env python3
"""Evidence-aware driver screen for the project's 1S supply and motor hypotheses."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Driver:
    part: str
    vm_min_v: float
    vm_max_v: float
    rms_a: float | None
    peak_a: float | None
    peak_duration_s: float | None
    rds_on_ohm: float | None
    source: str
    caveat: str


def evaluate(driver: Driver, supply_min_v: float, supply_max_v: float,
             motor_stall_a: float, motor_nominal_a: float) -> dict:
    """Return arithmetic compatibility flags; never infer a validated design pass."""
    if not (0 < supply_min_v <= supply_max_v and 0 < motor_nominal_a <= motor_stall_a):
        raise ValueError("invalid supply or motor current envelope")
    voltage_overlap = supply_max_v >= driver.vm_min_v and supply_min_v <= driver.vm_max_v
    supply_entirely_in_range = supply_min_v >= driver.vm_min_v and supply_max_v <= driver.vm_max_v
    rms_headroom = None if driver.rms_a is None else driver.rms_a - motor_stall_a
    bridge_loss_at_stall = None if driver.rds_on_ohm is None else motor_stall_a**2 * driver.rds_on_ohm
    peak_is_sustained = False
    return {
        "part": driver.part,
        "voltage_overlap": voltage_overlap,
        "supply_entirely_in_range": supply_entirely_in_range,
        "rms_headroom_a_vs_stall_hypothesis": rms_headroom,
        "ideal_bridge_conduction_loss_w_at_stall_hypothesis": bridge_loss_at_stall,
        "peak_is_sustained": peak_is_sustained,
        "status": "screen only; not a thermal/SOA or motor validation",
        "source": driver.source,
        "caveat": driver.caveat,
    }


CANDIDATES = (
    Driver("DRV8213", 1.65, 11.0, None, 4.0, 4.2e-6, 0.240,
           "https://www.ti.com/lit/ug/slvuco1a/slvuco1a.pdf",
           "4 A peak is specified for 4.2 us in the EVM guide; no sustained 2 A claim is inferred."),
    Driver("DRV8214", 1.65, 11.0, 2.0, 4.0, None, 0.240,
           "https://www.ti.com/lit/ds/symlink/drv8214.pdf",
           "4 A peak / 2 A RMS; thermal capability depends on package, PCB and operating conditions."),
    Driver("DRV8234", 4.5, 38.0, 2.0, 3.7, None, 0.600,
           "https://www.ti.com/lit/ds/symlink/drv8234.pdf",
           "4.5 V VM minimum excludes direct operation across a nominal 1S Li-ion range."),
)

if __name__ == "__main__":
    import json
    for candidate in CANDIDATES:
        print(json.dumps(evaluate(candidate, 3.0, 4.2, 2.0, 0.3), ensure_ascii=False))
