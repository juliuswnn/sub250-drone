"""File names of the station photos.

Part ids:
    coupon  C_<hole diameter x10>_<number>   C_23_5  = 5th coupon with a 2.3 mm hole
    drone   d_<drone>_<arm>                  d_01_03 = drone 1, arm 03

One photo per part:  C_23_5_back_20261224-123000.jpg
                     d_01_03_back_20261224-123000.jpg
"""
import re
from pathlib import Path

PART_ID_PATTERN = re.compile(r"C_\d{2}_\d+|d_\d{2}_\d{2}")


def is_valid_part_id(text: str) -> bool:
    """A coupon id like C_23_5 or a drone arm id like d_01_03."""
    return PART_ID_PATTERN.fullmatch(text) is not None


def coupon_id(diameter_tenths: int, number: int) -> str:
    """coupon_id(23, 5) -> 'C_23_5'."""
    return f"C_{diameter_tenths}_{number}"


def photo_name(part_id: str, light: str, stamp: str) -> str:
    return f"{part_id}_{light}_{stamp}.jpg"


def part_id_from_name(path: Path) -> str:
    """'C_23_5_back_....jpg' -> 'C_23_5'. The last two parts are light and time stamp."""
    return path.stem.rsplit("_", 2)[0]
