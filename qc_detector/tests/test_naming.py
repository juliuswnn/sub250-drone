"""station/naming.py: file names written and read back."""
from pathlib import Path

from station.naming import coupon_id, is_valid_part_id, part_id_from_name, photo_name


def test_is_valid_part_id():
    assert is_valid_part_id("C_23_5")
    assert is_valid_part_id("d_01_03")
    assert not is_valid_part_id("C235")
    assert not is_valid_part_id("d_01")


def test_coupon_id():
    assert coupon_id(23, 5) == "C_23_5"


def test_photo_name():
    assert photo_name("C_23_5", "back", "20261224-123000") == "C_23_5_back_20261224-123000.jpg"


def test_part_id_from_name():
    assert part_id_from_name(Path("C_23_5_back_20261224-123000.jpg")) == "C_23_5"
    assert part_id_from_name(Path("d_01_03_back_20261224-123000.jpg")) == "d_01_03"
