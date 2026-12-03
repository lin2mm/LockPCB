#!/usr/bin/env python3
"""Scenario calculator for tangential force and friction-clamp torque capacity."""
from dataclasses import dataclass
@dataclass(frozen=True)
class AdapterLoad:
    required_torque_nm: float
    radius_m: float
    tangential_force_n: float
    clamp_normal_force_n: float
    friction_coefficient: float
    friction_torque_nm: float
    torque_margin_nm: float
    safety_factor: float

def screen(required_torque_nm, radius_m, clamp_normal_force_n, friction_coefficient):
    if min(required_torque_nm,radius_m,clamp_normal_force_n,friction_coefficient) <= 0:
        raise ValueError('all scenario inputs must be positive')
    force=required_torque_nm/radius_m
    capacity=friction_coefficient*clamp_normal_force_n*radius_m
    return AdapterLoad(required_torque_nm,radius_m,force,clamp_normal_force_n,friction_coefficient,
                       capacity,capacity-required_torque_nm,capacity/required_torque_nm)
