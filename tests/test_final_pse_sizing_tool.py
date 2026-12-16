"""DSE pickers: hand calculations for the formulas, known parts for the pickers."""
import pytest

from data.battery_dataclasses import NON_DJI_BATTERIES
from data.motor_dataclass import DRONE_MOTORS, ESC_SYSTEMS
from sizing import final_pse_sizing_tool as pse


def find_by_name(items, attribute: str, name: str):
    """First catalogue item whose attribute equals name."""
    for item in items:
        if getattr(item, attribute) == name:
            return item
    raise LookupError(name)


def esc_motor_mass_g(pair) -> float:
    """Same mass rule as the DSE tool: 4-in-1 ESC once, single ESCs x 4."""
    esc, motor = pair
    if "4-in-1" in esc.model:
        esc_mass = esc.weight_g
    else:
        esc_mass = 4 * esc.weight_g
    return esc_mass + 4 * motor.weight_g


R_LINE = find_by_name(NON_DJI_BATTERIES, "name", "R-Line 750mAh 3S 95C (XT30)")
HV_2S = find_by_name(NON_DJI_BATTERIES, "name", "300mAh 2S 75C HV (PH2.0)")
ECO1404 = find_by_name(DRONE_MOTORS, "model", "ECO 1404 3700KV")
BLUESON = find_by_name(ESC_SYSTEMS, "model", "Blueson A2 65A 2-6S 4-in-1")

# Requirement of the chosen 4 inch system (from power.py)
P_MAX, P_AVG, Q_MAX, N_MAX_RPM = 141.5, 40.4, 0.0150, 22519


def test_mission_energy():
    # 1 h: 10 % at 100 W + 90 % at 50 W = 10 + 45 = 55 Wh
    assert pse.mission_energy(100, 50, 3600, 1, 0.1) == pytest.approx(55.0)


def test_eff():
    assert pse.eff(0.97, 0.90) == pytest.approx(0.873)


def test_compute_pack_energy():
    # 55 Wh * 1.2 reserve / (1.0 eff * 0.8 usable) = 82.5 Wh
    assert pse.compute_pack_energy(100, 50, 3600, 1, 0.1, 0.2, 1.0, 1.0, 0.8) == pytest.approx(82.5)


def test_compute_required_current():
    # 111 W / 11.1 V = 10 A
    assert pse.compute_required_current(111, 11.1, 1.0, 1.0) == pytest.approx(10.0)


def test_compute_required_current_per_motor():
    # 400 W / 4 motors / 10 V = 10 A
    assert pse.compute_required_current_per_motor(400, 4, 10, 1.0, 1.0) == pytest.approx(10.0)


def test_motor_torque_calculation():
    # 9.55 / 3700 * 12 A = 0.03097 N m
    assert pse.motor_torque_calculation(ECO1404) == pytest.approx(9.55 / 3700 * 12)


def test_battery_full_voltage():
    assert pse.battery_full_voltage(R_LINE) == pytest.approx(3 * 4.2)   # 12.6 V
    assert pse.battery_full_voltage(HV_2S) == pytest.approx(2 * 4.35)   # 8.7 V


def test_pick_non_dji_batteries():
    picks = pse.pick_non_dji_batteries(P_MAX, P_AVG, 300, 1, 0.1, 0.2, 0.97, 0.90, 0.8)
    assert R_LINE in picks
    for lighter, heavier in zip(picks, picks[1:]):     # lightest first
        assert lighter.mass_g <= heavier.mass_g


def test_esc_motor_compatible():
    assert pse.esc_motor_compatible(BLUESON, ECO1404, R_LINE, 4, P_MAX, 0.97, 0.90,
                                    Q_MAX, 0.1, n_max_rpm=N_MAX_RPM, kv_load_factor=0.75)


def test_esc_motor_combinations():
    pairs = pse.esc_motor_combinations(R_LINE, 4, P_MAX, 0.97, 0.90, Q_MAX, 0.1,
                                       n_max_rpm=N_MAX_RPM, kv_load_factor=0.75)
    assert (BLUESON, ECO1404) in pairs


def test_best_esc_motor_system():
    best = pse.best_esc_motor_system(R_LINE, 4, P_MAX, 0.97, 0.90, Q_MAX, 0.1)
    pairs = pse.esc_motor_combinations(R_LINE, 4, P_MAX, 0.97, 0.90, Q_MAX, 0.1)
    for pair in pairs:
        assert esc_motor_mass_g(best) <= esc_motor_mass_g(pair)
