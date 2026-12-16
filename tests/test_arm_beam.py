"""arm_beam.py against hand calculations (units in mm and N where it's easier)."""
import math

import pytest

from sizing import arm_beam


def test_second_moment_of_area():
    # 10 x 6 mm: 10 * 6^3 / 12 = 180 mm^4
    assert arm_beam.second_moment_of_area(10, 6) == pytest.approx(180)


def test_hollow_second_moment_of_area():
    # 12 x 6 with 1.68 walls, 1.0 skins: (12*216 - 8.64*4^3) / 12 = 169.92 mm^4
    assert arm_beam.hollow_second_moment_of_area(12, 6, 1.68, 1.0) == pytest.approx(169.92)
    # shell thicker than the section -> solid
    assert arm_beam.hollow_second_moment_of_area(4, 2, 3, 3) == pytest.approx(4 * 8 / 12)


def test_bending_stress():
    # 24.5 N on 60 mm, I = 180 mm^4, h = 6: 24.5*60*3/180 = 24.5 N/mm^2 (MPa)
    assert arm_beam.bending_stress(24.5, 60, 180, 6) == pytest.approx(24.5)


def test_cantilever_stiffness():
    # 3 * 2750 * 180 / 60^3 = 6.875 N/mm
    assert arm_beam.cantilever_stiffness(2750, 180, 60) == pytest.approx(6.875)


def test_first_bending_frequency():
    # sqrt(4000 / 0.01) / 2pi = 632.5 / 6.283 = 100.66 Hz
    assert arm_beam.first_bending_frequency(4000, 0.01) == pytest.approx(632.456 / (2 * math.pi))


def test_printed_cross_section_area():
    # 12 x 6 = 72; core 8.64 x 4 = 34.56; shell 37.44 + 0.3 * 34.56 = 47.808 mm^2
    assert arm_beam.printed_cross_section_area(12, 6, 1.68, 1.0, 0.3) == pytest.approx(47.808)
