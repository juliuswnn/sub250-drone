"""dataset/hole_finder.py with a drawn test image and hand calculations."""
import math

import cv2
import numpy as np
import pytest

from dataset.hole_finder import circularity, find_holes, is_hole, order_clockwise, yolo_box


def test_circularity():
    # circle r = 10: A = 100 pi, P = 20 pi -> 4 pi 100 pi / (400 pi^2) = 1.0
    assert circularity(100 * math.pi, 20 * math.pi) == pytest.approx(1.0)
    # square side 10: 4 pi 100 / 40^2 = 0.785
    assert circularity(100, 40) == pytest.approx(math.pi / 4)


def test_is_hole():
    assert is_hole(80, 0.9)
    assert not is_hole(80, 0.5)      # not round
    assert not is_hole(300, 0.95)    # far too big (e.g. the light pad around the part)


def test_find_holes_in_drawn_image():
    # dark part on a bright pad, with 4 bright holes of radius 40 px
    image = np.full((600, 800), 240, np.uint8)
    cv2.circle(image, (400, 300), 250, 40, -1)
    centres = ((340, 240), (460, 240), (460, 360), (340, 360))
    for centre in centres:
        cv2.circle(image, centre, 40, 255, -1)
    holes = find_holes(image)
    assert len(holes) == 4
    for x, y, radius in holes:
        assert radius == pytest.approx(40, abs=2)


def test_order_clockwise():
    # given shuffled: bottom left, top right, top left, bottom right
    holes = [(0, 10, 1), (10, 0, 1), (0, 0, 1), (10, 10, 1)]
    ordered = order_clockwise(holes)
    assert ordered == [(0, 0, 1), (10, 0, 1), (10, 10, 1), (0, 10, 1)]


def test_yolo_box():
    # hole at (400, 300), r = 40, padding 0.3: side = 80 * 1.3 = 104 px
    x, y, w, h = yolo_box((400, 300, 40), 800, 600)
    assert (x, y) == pytest.approx((0.5, 0.5))
    assert (w, h) == pytest.approx((104 / 800, 104 / 600))
