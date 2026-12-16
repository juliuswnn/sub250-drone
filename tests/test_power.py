"""power.py against hand calculations (4 inch prop, 250 g quad)."""
import math

import pytest

from sizing.power import (disk_area_m2, prop_requirement, rotor_speed_rps,
                          shaft_power_per_rotor_w, torque_per_rotor_nm)

D = 0.1016                    # 4 inch [m]
T_HOVER = 0.25 * 9.80665 / 4  # 0.6129 N per rotor


def test_disk_area():
    # pi * 0.0508^2 = 8.107e-3 m^2
    assert disk_area_m2(D) == pytest.approx(8.107e-3, rel=1e-3)


def test_shaft_power():
    # T^1.5 / sqrt(2 * 1.225 * 8.107e-3) / 0.5 = 0.4798 / 0.14093 / 0.5 = 6.81 W
    assert shaft_power_per_rotor_w(T_HOVER, D, 0.5) == pytest.approx(6.81, rel=5e-3)


def test_rotor_speed():
    # sqrt(0.6129 / (0.10 * 1.225 * 0.1016^4)) = 216.7 rev/s
    assert rotor_speed_rps(T_HOVER, D, 0.10) == pytest.approx(216.7, rel=2e-3)


def test_torque():
    # 10 W at 100 rev/s: 10 / (2 pi 100) = 0.01592 N m
    assert torque_per_rotor_nm(10.0, 100.0) == pytest.approx(10.0 / (2 * math.pi * 100.0))


def test_prop_requirement():
    # hover total = 4 x 6.81 = 27.2 W, max (TW 3) = 3^1.5 x 27.2 = 141.5 W
    req = prop_requirement(D, 0.250, 4, 1.3, 3.0, 0.5, 0.10)
    assert req.p_hover_total_w == pytest.approx(27.2, abs=0.1)
    assert req.p_max_total_w == pytest.approx(141.5, abs=0.2)
