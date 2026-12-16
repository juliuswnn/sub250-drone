"""Find the motor holes in a backlit photo with plain OpenCV.

Light pad under the part: plastic is dark, a hole lets light through and shows
up as a small bright circle. Used to place the label boxes automatically.
"""
import math

import cv2
import numpy as np

import config as cfg

Hole = tuple[float, float, float]        # x, y, radius [px]


def circularity(area: float, perimeter: float) -> float:
    """4 pi A / P^2: 1.0 for a circle, lower for anything else."""
    if perimeter == 0:
        return 0.0
    return 4.0 * math.pi * area / perimeter ** 2


def is_hole(diameter_px: float, roundness: float) -> bool:
    """Right size and round enough to be a motor hole."""
    smallest, largest = cfg.HOLE_DIAMETER_RANGE_PX
    right_size = smallest <= diameter_px <= largest
    return right_size and roundness >= cfg.HOLE_MIN_CIRCULARITY


def find_holes(gray: np.ndarray) -> list[Hole]:
    """All bright, round spots of hole size in a greyscale photo."""
    _, bright = cv2.threshold(gray, cfg.BRIGHT_THRESHOLD, 255, cv2.THRESH_BINARY)
    contours, _ = cv2.findContours(bright, cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)

    holes = []
    for contour in contours:
        roundness = circularity(cv2.contourArea(contour), cv2.arcLength(contour, True))
        (x, y), radius = cv2.minEnclosingCircle(contour)
        if is_hole(2.0 * radius, roundness):
            holes.append((x, y, radius))
    return holes


def order_clockwise(holes: list[Hole]) -> list[Hole]:
    """Hole 1 = top left, then clockwise (image y points down)."""
    centre_x = 0.0
    centre_y = 0.0
    for x, y, _ in holes:
        centre_x += x / len(holes)
        centre_y += y / len(holes)

    def angle(hole: Hole) -> float:
        x, y, _ = hole
        return math.atan2(y - centre_y, x - centre_x)    # top left = -135 deg comes first

    return sorted(holes, key=angle)


def yolo_box(hole: Hole, image_width: int, image_height: int) -> tuple[float, float, float, float]:
    """Square box around a hole, as YOLO wants it: x_centre, y_centre, w, h, all 0-1."""
    x, y, radius = hole
    side = 2.0 * radius * (1.0 + cfg.BOX_PADDING)
    return x / image_width, y / image_height, side / image_width, side / image_height
