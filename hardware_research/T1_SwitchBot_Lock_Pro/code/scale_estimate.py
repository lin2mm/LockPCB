#!/usr/bin/env python3
"""Estimate dimensions from a calibrated photo reference; results need image review."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Estimate:
    millimeters: float
    uncertainty_mm: float
    scale_px_per_mm: float


def estimate_dimension(measured_pixels: float, reference_pixels: float, reference_mm: float,
                       pixel_uncertainty: float = 1.0, reference_uncertainty_mm: float = 0.0) -> Estimate:
    if min(measured_pixels, reference_pixels, reference_mm) <= 0:
        raise ValueError("pixel lengths and reference dimension must be positive")
    if pixel_uncertainty < 0 or reference_uncertainty_mm < 0:
        raise ValueError("uncertainties cannot be negative")
    scale = reference_pixels / reference_mm
    value = measured_pixels / scale
    # First-order worst-case bound from independent edge/scale/reference uncertainties.
    relative = pixel_uncertainty / measured_pixels + pixel_uncertainty / reference_pixels + reference_uncertainty_mm / reference_mm
    return Estimate(value, value * relative, scale)
