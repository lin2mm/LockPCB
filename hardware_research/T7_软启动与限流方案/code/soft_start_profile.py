#!/usr/bin/env python3
"""Generate a linear PWM soft-start schedule; not a motor-specific validated profile."""

def pwm_schedule(start_percent: float = 30.0, end_percent: float = 85.0, duration_ms: int = 20, step_ms: int = 1):
    if not (0 <= start_percent <= 100 and 0 <= end_percent <= 100):
        raise ValueError("PWM duty must be within 0..100 percent")
    if duration_ms <= 0 or step_ms <= 0 or step_ms > duration_ms:
        raise ValueError("duration and step must be positive, with step <= duration")
    steps = duration_ms // step_ms
    return [(i * step_ms, start_percent + (end_percent - start_percent) * i / steps)
            for i in range(steps + 1)]
