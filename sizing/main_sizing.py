"""Sizing of the sub-250 g drone: propulsion and arm cross-section.

1. Propulsion: for every prop -> power/torque -> batteries -> ESC + motor.
   The pickers in final_pse_sizing_tool.py only return parts that pass all checks.
2. Arms: every width x height from parameters.py as a cantilever, flight and crash.

Run from the repo root:  python3 -m sizing.main_sizing
"""
import math
from dataclasses import dataclass

from data.parameters import *
from data.props_dataclasses import DRONESHOP_PROPS
from sizing import arm_beam
from sizing.final_pse_sizing_tool import (compute_pack_energy, esc_motor_combinations,
                                          pick_non_dji_batteries)
from sizing.power import PropRequirement, prop_requirement, rotor_speed_rps


@dataclass
class PropulsionSystem:
    prop: object
    req: PropRequirement
    battery: object
    esc: object
    motor: object
    mass_g: float
    price_eur: float

    @property
    def score(self) -> float:
        return self.mass_g + self.price_eur / EUR_PER_GRAM


@dataclass
class ArmResult:
    width_mm: float
    height_mm: float
    sigma_crash_solid_pa: float
    sigma_crash_shell_pa: float
    deflection_m: float
    f1_hz: float
    mass_four_arms_g: float


# --- 1. Propulsion -------------------------------------------------------------

def esc_mass_g(esc) -> float:
    """A 4-in-1 ESC counts once, single ESCs once per rotor."""
    if "4-in-1" in esc.model:
        return esc.weight_g
    return esc.weight_g * N_ROTORS


def system_price_eur(prop, battery, esc, motor) -> float:
    """Enough prop packs for all rotors + 1 battery + ESC(s) + motors."""
    prop_packs = math.ceil(N_ROTORS / prop.n_per_pack)
    if "4-in-1" in esc.model:
        esc_price = esc.price_eur
    else:
        esc_price = esc.price_eur * N_ROTORS
    return prop_packs * prop.price_eur + battery.price + esc_price + N_ROTORS * motor.price_eur


def find_propulsion_systems() -> list[PropulsionSystem]:
    """Every feasible prop + battery + ESC + motor, best score first.

    The checks (voltage, current, power, torque, rpm, C-rating, energy) are done
    inside pick_non_dji_batteries and esc_motor_combinations.
    """
    systems = []
    for prop in DRONESHOP_PROPS:
        if math.isnan(prop.weight_g):            # no weight known: can't size it
            continue

        req = prop_requirement(prop.diameter_in * INCH_TO_M, DESIGN_MASS_KG,
                               N_ROTORS, TW_AVG, TW_MAX,
                               FIGURE_OF_MERIT, CT_STATIC)
        batteries = pick_non_dji_batteries(
            req.p_max_total_w, req.p_avg_total_w, AVG_FLIGHT_TIME_S, NUMBER_OF_FLIGHTS,
            FRACTION_FLIGHT_MAX_POWER, M_RESERVE, ETA_ESC, ETA_MOTOR,
            F_USABLE, v_bus=None, max_weight_g=MAX_BATTERY_MASS_G)

        for battery in batteries:
            pairs = esc_motor_combinations(battery, N_ROTORS, req.p_max_total_w,
                                           ETA_ESC, ETA_MOTOR, req.q_max_per_rotor_nm,
                                           TORQUE_SAFETY_FACTOR,
                                           n_max_rpm=req.n_max_rps * RPS_TO_RPM,
                                           kv_load_factor=KV_LOAD_FACTOR)
            for esc, motor in pairs:
                price = system_price_eur(prop, battery, esc, motor)
                if math.isnan(price):            # no price known: can't rank it
                    continue
                mass = (N_ROTORS * (prop.weight_g + motor.weight_g)
                        + battery.mass_g + esc_mass_g(esc))
                systems.append(PropulsionSystem(prop, req, battery, esc, motor, mass, price))

    systems.sort(key=lambda system: system.score)
    return systems


def print_propulsion(system: PropulsionSystem, n_feasible: int) -> None:
    req = system.req
    e_pack = system.battery.voltage_V * system.battery.capacity_mAh / 1000.0
    e_need = compute_pack_energy(req.p_max_total_w, req.p_avg_total_w, AVG_FLIGHT_TIME_S,
                                 NUMBER_OF_FLIGHTS, FRACTION_FLIGHT_MAX_POWER,
                                 M_RESERVE, ETA_ESC, ETA_MOTOR, F_USABLE)
    lines = [
        f"PROPULSION  ({n_feasible} feasible systems, best score shown)",
        f"  prop      {system.prop.brand} {system.prop.model}"
        f"  ({system.prop.diameter_in:.0f}\" x {system.prop.pitch_in})",
        f"  motor     {system.motor.brand} {system.motor.model}",
        f"  ESC       {system.esc.brand} {system.esc.model}",
        f"  battery   {system.battery.brand} {system.battery.name}",
        f"  mass      {system.mass_g:.1f} g      price  {system.price_eur:.2f} EUR",
        f"  power     hover {req.p_hover_total_w:.1f} W | avg {req.p_avg_total_w:.1f} W"
        f" | max {req.p_max_total_w:.1f} W",
        f"  rotor     max {req.n_max_rps * RPS_TO_RPM:.0f} rpm"
        f" | torque {req.q_max_per_rotor_nm * 1000:.1f} mN m",
        f"  energy    pack {e_pack:.2f} Wh | needed {e_need:.2f} Wh"
        f" ({AVG_FLIGHT_TIME_S:.0f} s flight)",
        "",
    ]
    print("\n".join(lines))


# --- 2. Arms ---------------------------------------------------------------------

def arm_loads() -> tuple[float, float, float]:
    """Flight load, crash load [N] and allowable stress in the crash case [Pa]."""
    weight_n = DESIGN_MASS_KG * G0
    f_flight = TW_MAX * weight_n / N_ROTORS
    f_crash = CRASH_LOAD_FACTOR_G * weight_n
    allowable = PLA_BENDING_STRENGTH_PA * PRINT_KNOCKDOWN / ARM_SAFETY_FACTOR
    return f_flight, f_crash, allowable


def size_arm(width_mm: float, height_mm: float) -> ArmResult:
    """One arm section: crash stress solid and as printed (shell), plus stiffness."""
    b = width_mm * MM_TO_M
    h = height_mm * MM_TO_M
    L = ARM_LENGTH_M
    t_side = PRINT_WALL_LOOPS * PRINT_LINE_WIDTH_MM * MM_TO_M
    t_top = PRINT_TOP_BOTTOM_LAYERS * PRINT_LAYER_HEIGHT_MM * MM_TO_M
    f_flight, f_crash, _ = arm_loads()

    i_solid = arm_beam.second_moment_of_area(b, h)
    i_shell = arm_beam.hollow_second_moment_of_area(b, h, t_side, t_top)
    k = arm_beam.cantilever_stiffness(PLA_BENDING_MODULUS_PA, i_shell, L)
    area = arm_beam.printed_cross_section_area(b, h, t_side, t_top, PRINT_INFILL_FRACTION)
    m_arm = area * L * PLA_DENSITY_KG_M3
    m_eff = ARM_TIP_MASS_KG + CANTILEVER_EFFECTIVE_MASS_FACTOR * m_arm

    return ArmResult(
        width_mm=width_mm,
        height_mm=height_mm,
        sigma_crash_solid_pa=arm_beam.bending_stress(f_crash, L, i_solid, h),
        sigma_crash_shell_pa=arm_beam.bending_stress(f_crash, L, i_shell, h),
        deflection_m=f_flight / k,
        f1_hz=arm_beam.first_bending_frequency(k, m_eff),
        mass_four_arms_g=N_ROTORS * m_arm * KG_TO_G,
    )


def verdict(stress_pa: float, allowable_pa: float) -> str:
    if stress_pa <= allowable_pa:
        return "ok"
    return "weak"


def print_arm_sweep(prop_diameter_m: float) -> None:
    """Table of every width x height in parameters.py."""
    f_flight, f_crash, allowable = arm_loads()
    hover_thrust = DESIGN_MASS_KG * G0 / N_ROTORS
    hover_hz = rotor_speed_rps(hover_thrust, prop_diameter_m, CT_STATIC)
    mpa = PA_TO_MPA

    print(f"ARMS  (L = {ARM_LENGTH_M * M_TO_MM:.0f} mm, flight {f_flight:.2f} N,"
          f" crash {f_crash:.1f} N, allowed {allowable * mpa:.1f} MPa,"
          f" rotor hover {hover_hz:.0f} Hz)")
    print(f"  shell = {PRINT_WALL_LOOPS} walls + {PRINT_TOP_BOTTOM_LAYERS} top/bottom"
          f" layers, infill ignored for strength")
    print("  b x h [mm] | crash solid    | crash shell    | deflection | f1 [Hz] | 4 arms [g]")
    for width in ARM_WIDTHS_MM:
        for height in ARM_HEIGHTS_MM:
            arm = size_arm(width, height)
            solid = arm.sigma_crash_solid_pa
            shell = arm.sigma_crash_shell_pa
            print(f"  {width:3.0f} x {height:<4.0f} | {solid * mpa:5.1f} MPa {verdict(solid, allowable):4s}"
                  f" | {shell * mpa:5.1f} MPa {verdict(shell, allowable):4s}"
                  f" | {arm.deflection_m * M_TO_MM:7.3f} mm | {arm.f1_hz:7.0f}"
                  f" | {arm.mass_four_arms_g:8.1f}")


def main() -> None:
    systems = find_propulsion_systems()
    if not systems:
        raise SystemExit("No propulsion system passes all checks. Change parameters.py.")
    best = systems[0]

    print_propulsion(best, len(systems))
    print_arm_sweep(best.prop.diameter_in * INCH_TO_M)


if __name__ == "__main__":
    main()
