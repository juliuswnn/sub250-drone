"""Sizing loop: propeller -> power/torque -> battery -> ESC + motor.

For every propeller:
  1. power and torque needed (power.py, from the prop diameter)
  2. batteries that meet that power and energy (pick_non_dji_batteries)
  3. for each battery, all feasible ESC + motor pairs (esc_motor_combinations,
     incl. the KV checks: fast enough for n_max, not too much power at full throttle)
  4. store mass, price and score (mass + price / EUR_PER_GRAM) of every
     prop + battery + ESC + motor system
The N_TOP systems with the lowest score are printed.

Run from the repository root:  python3 -m sizing.main_sizing
"""
import math

from sizing.final_pse_sizing_tool import (
    battery_full_voltage,
    compute_pack_energy,
    esc_motor_combinations,
    pick_non_dji_batteries,
    print_candidates,
    print_prop_system_option,
)
from sizing.power import prop_requirement
from sizing.props_dataclasses import DRONESHOP_PROPS

from sizing.parameters import *  # noqa: F401,F403  (all sizing inputs)

INCH = 0.0254


def esc_mass_g(esc) -> float:
    """Same rule as the DSE tool: a 4-in-1 counts once, single ESCs x n_rotors."""
    return esc.weight_g if "4-in-1" in esc.model else esc.weight_g * N_ROTORS


def system_price_eur(prop, battery, esc, motor) -> float:
    """Total price: enough prop packs for all rotors, 1 battery, ESC(s), motors."""
    prop_packs = math.ceil(N_ROTORS / prop.n_per_pack)
    esc_price = esc.price_eur if "4-in-1" in esc.model else esc.price_eur * N_ROTORS
    return (prop_packs * prop.price_eur + battery.price
            + esc_price + N_ROTORS * motor.price_eur)


def verify_system(prop, req, battery, esc, motor):
    """Recompute every requirement for one finished system, independent of the search.

    Returns a list of (check, ok, detail) tuples.
    """
    eff = ETA_ESC * ETA_MOTOR
    v_nom = battery.voltage_V
    v_full = battery_full_voltage(battery)
    p1_max = req.p_max_total_w / N_ROTORS                      # shaft power per rotor
    n_max_rpm = req.n_max_rps * 60.0
    n_full_rpm = motor.kv_rpm_per_V * v_nom * KV_LOAD_FACTOR
    i_motor_max = p1_max / eff / v_nom                         # per motor at max thrust
    p1_full = p1_max * (n_full_rpm / n_max_rpm) ** 3           # per motor at full throttle
    i_motor_full = p1_full / eff / v_nom
    i_batt_limit = battery.capacity_mAh / 1000.0 * battery.c_rating_cont
    q_need = req.q_max_per_rotor_nm * (1.0 + TORQUE_SAFETY_FACTOR)
    q_motor = 9.55 / motor.kv_rpm_per_V * motor.max_cont_current_A
    e_need = compute_pack_energy(req.p_max_total_w, req.p_avg_total_w, AVG_FLIGHT_TIME_S,
                                 NUMBER_OF_FLIGHTS, FRACTION_FLIGHT_MAX_POWER, M_RESERVE,
                                 ETA_ESC, ETA_MOTOR, F_USABLE)
    e_pack = v_nom * battery.capacity_mAh / 1000.0

    return [
        ("Full-charge voltage vs motor", v_full <= motor.max_voltage_V,
         f"{v_full:.1f} V <= {motor.max_voltage_V:.1f} V"),
        ("Voltage window ESC", esc.min_voltage_V <= v_nom and v_full <= esc.max_voltage_V,
         f"{esc.min_voltage_V:.1f} <= {v_nom:.1f} and {v_full:.1f} <= {esc.max_voltage_V:.1f} V"),
        ("Reaches max-thrust rpm", n_full_rpm >= n_max_rpm,
         f"{n_full_rpm:.0f} >= {n_max_rpm:.0f} rpm"),
        ("Motor current at max thrust", i_motor_max <= motor.max_cont_current_A,
         f"{i_motor_max:.1f} A <= {motor.max_cont_current_A:.1f} A"),
        ("Motor power at full throttle", p1_full <= motor.max_power_W,
         f"{p1_full:.0f} W <= {motor.max_power_W:.0f} W"),
        ("Motor/ESC current at full throttle",
         i_motor_full <= min(motor.max_cont_current_A, esc.max_cont_current_A),
         f"{i_motor_full:.1f} A <= {min(motor.max_cont_current_A, esc.max_cont_current_A):.1f} A"),
        ("Battery current at full throttle", N_ROTORS * i_motor_full <= i_batt_limit,
         f"{N_ROTORS * i_motor_full:.1f} A <= {i_batt_limit:.1f} A (C-rating)"),
        ("Motor torque", q_motor >= q_need,
         f"{q_motor * 1000:.1f} >= {q_need * 1000:.1f} mN m"),
        ("Battery energy", e_pack >= e_need, f"{e_pack:.2f} Wh >= {e_need:.2f} Wh"),
    ]


def main() -> None:
    systems = []
    skipped = []

    for prop in DRONESHOP_PROPS:
        if math.isnan(prop.weight_g):
            skipped.append(f"{prop.brand} {prop.model}")
            continue

        req = prop_requirement(prop.diameter_in * INCH, DESIGN_MASS_KG, N_ROTORS,
                               TW_AVG, TW_MAX, FIGURE_OF_MERIT, CT_STATIC)

        batteries = pick_non_dji_batteries(
            req.p_max_total_w, req.p_avg_total_w, AVG_FLIGHT_TIME_S, NUMBER_OF_FLIGHTS,
            FRACTION_FLIGHT_MAX_POWER, M_RESERVE, ETA_ESC, ETA_MOTOR, F_USABLE,
            v_bus=None, max_weight_g=MAX_BATTERY_MASS_G)

        for battery in batteries:
            pairs = esc_motor_combinations(battery, N_ROTORS, req.p_max_total_w, ETA_ESC,
                                           ETA_MOTOR, req.q_max_per_rotor_nm,
                                           TORQUE_SAFETY_FACTOR,
                                           n_max_rpm=req.n_max_rps * 60.0,
                                           kv_load_factor=KV_LOAD_FACTOR)
            for esc, motor in pairs:
                price = system_price_eur(prop, battery, esc, motor)
                if math.isnan(price):          # part without a price: cannot be ranked
                    continue
                mass = (N_ROTORS * prop.weight_g + battery.mass_g
                        + esc_mass_g(esc) + N_ROTORS * motor.weight_g)
                score = mass + price / EUR_PER_GRAM
                systems.append((score, mass, price, prop, req, battery, esc, motor))

    systems.sort(key=lambda s: s[0])

    print(f"{len(systems)} feasible systems found.")
    if skipped:
        print(f"Skipped {len(skipped)} props without weight: {', '.join(skipped)}")

    for rank, (score, mass, price, prop, req, battery, esc, motor) in enumerate(
            systems[:N_TOP], start=1):
        print(f"\n===== #{rank}: {mass:.1f} g, {price:.2f} EUR (score {score:.1f}) =====")
        print(f"Prop: {prop.brand} {prop.model}, {prop.diameter_in}\" x {prop.pitch_in}, "
              f"{prop.weight_g} g each ({N_ROTORS * prop.weight_g:.1f} g total)")
        print(f"  Hover / avg / max power : {req.p_hover_total_w:.1f} / "
              f"{req.p_avg_total_w:.1f} / {req.p_max_total_w:.1f} W total")
        print(f"  Max rotor speed         : {req.n_max_rps * 60:.0f} rpm")
        print(f"  Max torque per rotor    : {req.q_max_per_rotor_nm * 1000:.1f} mN m")
        print(f"  Min. KV on {battery.voltage_V} V      : "
              f"{req.n_max_rps * 60.0 / (battery.voltage_V * KV_LOAD_FACTOR):.0f} rpm/V")
        print("Battery:")
        print_candidates([battery])
        print("ESC + motor:")
        print_prop_system_option((esc, motor), N_ROTORS)
        print("Verification:")
        checks = verify_system(prop, req, battery, esc, motor)
        for name, ok, detail in checks:
            print(f"  [{'PASS' if ok else 'FAIL'}] {name:36s} {detail}")
        if not all(ok for _, ok, _ in checks):
            print("  !!! This system fails a check: do not use it.")


if __name__ == "__main__":
    main()
