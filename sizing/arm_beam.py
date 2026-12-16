"""Arm sizing: each arm is a cantilever beam with the motor at the tip.

Load cases
    flight: max thrust of one motor (TW_MAX x weight / N_ROTORS)
    crash:  CRASH_LOAD_FACTOR_G x the whole weight on ONE arm (assumption)

The printed arm is not solid: the slicer makes a shell (walls + top/bottom
skins) around sparse infill. For strength only the shell counts.
"""
import math


def second_moment_of_area(b: float, h: float) -> float:
    """I of a solid rectangle b x h about its neutral axis [m^4]."""
    return b * h ** 3 / 12.0


def hollow_second_moment_of_area(b: float, h: float, t_side: float, t_top: float) -> float:
    """I of a printed shell: outer b x h minus the inner (infill) part [m^4].

    If the shell is thicker than half the section, the arm is simply solid.
    """
    b_in = b - 2.0 * t_side
    h_in = h - 2.0 * t_top
    if b_in <= 0 or h_in <= 0:
        return second_moment_of_area(b, h)
    return (b * h ** 3 - b_in * h_in ** 3) / 12.0


def bending_stress(force: float, length: float, i_area: float, h: float) -> float:
    """Max stress at the clamped end: sigma = F L / W, with W = I / (h/2) [Pa]."""
    return force * length * (h / 2.0) / i_area


def cantilever_stiffness(e_mod: float, i_area: float, length: float) -> float:
    """Tip stiffness k = 3 E I / L^3 [N/m]."""
    return 3.0 * e_mod * i_area / length ** 3


def first_bending_frequency(stiffness: float, effective_mass: float) -> float:
    """f1 = sqrt(k / m) / (2 pi) [Hz]."""
    return math.sqrt(stiffness / effective_mass) / (2.0 * math.pi)


def printed_cross_section_area(b: float, h: float, t_side: float, t_top: float,
                               infill_fraction: float) -> float:
    """Plastic in the cross-section: full shell + infill share of the core [m^2]."""
    core = max(b - 2.0 * t_side, 0.0) * max(h - 2.0 * t_top, 0.0)
    return b * h - core + infill_fraction * core
