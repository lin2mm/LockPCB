#!/usr/bin/env python3
"""Audit board-envelope area against an explicit outline and edge keepout assumption."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Envelope:
    width_mm: float
    length_mm: float
    edge_keepout_mm: float
    gross_area_mm2: float
    inset_area_mm2: float
    area_removed_mm2: float
    usable_ratio: float

def audit(width_mm, length_mm, edge_keepout_mm):
    if min(width_mm,length_mm) <= 0 or edge_keepout_mm < 0:
        raise ValueError('dimensions must be positive and keepout nonnegative')
    iw, il = width_mm-2*edge_keepout_mm, length_mm-2*edge_keepout_mm
    if iw <= 0 or il <= 0: raise ValueError('edge keepout consumes the outline')
    gross=width_mm*length_mm; inset=iw*il
    return Envelope(width_mm,length_mm,edge_keepout_mm,gross,inset,gross-inset,inset/gross)
