"""station/naming.py: file names written and read back."""
from pathlib import Path

from station.naming import is_valid_part_id, part_id_from_name, photo_name


def test_is_valid_part_id():
    assert is_valid_part_id("h017")
    assert not is_valid_part_id("h_017")


def test_photo_name():
    assert photo_name("h017", "back", "20261216-101500") == "h017_back_20261216-101500.jpg"


def test_part_id_from_name():
    assert part_id_from_name(Path("h017_back_20261216-101500.jpg")) == "h017"
