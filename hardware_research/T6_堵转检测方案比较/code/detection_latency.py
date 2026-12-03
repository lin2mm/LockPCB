#!/usr/bin/env python3
"""Compare candidate sample-window detection latency; no sensor is validated."""
from dataclasses import dataclass
@dataclass(frozen=True)
class WindowLatency:
    sample_rate_hz: float
    required_samples: int
    lower_bound_s: float
    upper_bound_s: float
    samples_per_revolution: float | None

def window_latency(sample_rate_hz, required_samples, motor_rpm=None):
    if sample_rate_hz <= 0 or required_samples < 1 or (motor_rpm is not None and motor_rpm <= 0):
        raise ValueError('positive sample rate/RPM and positive sample count required')
    dt = 1.0/sample_rate_hz
    spr = None if motor_rpm is None else sample_rate_hz/(motor_rpm/60)
    return WindowLatency(sample_rate_hz, required_samples, (required_samples-1)*dt,
                         required_samples*dt, spr)
