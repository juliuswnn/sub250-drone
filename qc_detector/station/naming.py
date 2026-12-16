"""File names of the station photos. No camera needed, so this is tested on the Mac.

One photo per coupon, Example:  h017_back_20261216-101500.jpg
"""
from pathlib import Path


def is_valid_part_id(text: str) -> bool:
    """Only letters and digits, so '_' stays free as the separator."""
    return text.isalnum()


def photo_name(part_id: str, light: str, stamp: str) -> str:
    return f"{part_id}_{light}_{stamp}.jpg"


def part_id_from_name(path: Path) -> str:
    """'h017_back_....jpg' -> 'h017'. Used to keep a coupon in one data split."""
    return path.stem.split("_")[0]
