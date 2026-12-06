"""Power and torque needed per propeller, from momentum theory.
Everything is computed for ONE rotor; vehicle total = n_rotors x per-rotor.
"""

import math
from dataclasses import dataclass

RHO = 1.225  # air density at sea level [kg/m^3]


def disk_area_m2(prop_diameter_m: float) -> float:
    """A = pi R^2 of one rotor [m^2].  [2]"""
    return math.pi * (prop_diameter_m / 2.0) ** 2


def shaft_power_per_rotor_w(thrust_per_rotor_n: float, prop_diameter_m: float,
                            figure_of_merit: float, rho: float = RHO) -> float:
    """P = T^1.5 / sqrt(2 rho A) / FM for one rotor [W].  [1]"""
    p_ideal = thrust_per_rotor_n ** 1.5 / math.sqrt(2.0 * rho * disk_area_m2(prop_diameter_m))
    return p_ideal / figure_of_merit


def rotor_speed_rps(thrust_per_rotor_n: float, prop_diameter_m: float,
                    ct_static: float, rho: float = RHO) -> float:
    """n from C_T = T / (rho n^2 D^4) [rev/s].  [3]"""
    return math.sqrt(thrust_per_rotor_n / (ct_static * rho * prop_diameter_m ** 4))


def torque_per_rotor_nm(shaft_power_per_rotor: float, speed_rps: float) -> float:
    """Q = P / (2 pi n) for one rotor [N m].  [3]"""
    return shaft_power_per_rotor / (2.0 * math.pi * speed_rps)


@dataclass
class PropRequirement:
    p_hover_total_w: float
    p_avg_total_w: float
    p_max_total_w: float
    n_max_rps: float
    q_max_per_rotor_nm: float


def prop_requirement(prop_diameter_m: float, mass_kg: float, n_rotors: int,
                     tw_avg: float, tw_max: float, figure_of_merit: float,
                     ct_static: float, g: float = 9.80665) -> PropRequirement:
    """Power (vehicle totals) and max torque (per rotor) for one prop diameter."""
    t_hover = mass_kg * g / n_rotors  # thrust per rotor in hover [N]
    p1_hover = shaft_power_per_rotor_w(t_hover, prop_diameter_m, figure_of_merit)
    p1_avg = shaft_power_per_rotor_w(tw_avg * t_hover, prop_diameter_m, figure_of_merit)
    p1_max = shaft_power_per_rotor_w(tw_max * t_hover, prop_diameter_m, figure_of_merit)
    n_max = rotor_speed_rps(tw_max * t_hover, prop_diameter_m, ct_static)
    return PropRequirement(
        p_hover_total_w=n_rotors * p1_hover,
        p_avg_total_w=n_rotors * p1_avg,
        p_max_total_w=n_rotors * p1_max,
        n_max_rps=n_max,
        q_max_per_rotor_nm=torque_per_rotor_nm(p1_max, n_max),
    )
