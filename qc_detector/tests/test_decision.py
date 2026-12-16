"""model/decision.py: overlap and verdict rules."""
import pytest

from model.decision import (best_match, coupon_verdict, detections_to_verdicts, hole_verdict,
                            iou, keep_detections)

FIT, NO_FIT = 0, 1


def test_iou():
    # two 2x2 boxes overlapping 1x2: 2 / (4 + 4 - 2) = 1/3
    assert iou((0, 0, 2, 2), (1, 0, 3, 2)) == pytest.approx(1 / 3)
    assert iou((0, 0, 1, 1), (2, 2, 3, 3)) == 0.0


def test_hole_verdict():
    assert hole_verdict(NO_FIT, 0.2, 0.5) == "no_fit"
    assert hole_verdict(FIT, 0.8, 0.5) == "fit"
    assert hole_verdict(FIT, 0.3, 0.5) == "doubt"


def test_coupon_verdict():
    assert coupon_verdict(["fit", "fit", "fit", "fit"], 4) == "PASS"
    assert coupon_verdict(["fit", "no_fit", "fit", "fit"], 4) == "REJECT"
    assert coupon_verdict(["fit", "doubt", "fit", "fit"], 4) == "DOUBT"
    assert coupon_verdict(["fit", "fit", "fit"], 4) == "DOUBT"      # a hole not found


def test_keep_detections():
    detections = [(FIT, 0.05, (0, 0, 1, 1)), (FIT, 0.5, (0, 0, 1, 1))]
    assert keep_detections(detections, 0.1) == [(FIT, 0.5, (0, 0, 1, 1))]


def test_detections_to_verdicts():
    detections = [(FIT, 0.9, (0, 0, 1, 1)), (NO_FIT, 0.6, (0, 0, 1, 1))]
    assert detections_to_verdicts(detections, 0.5) == ["fit", "no_fit"]


def test_best_match():
    near = (FIT, 0.9, (0, 0, 2, 2.2))
    far = (FIT, 0.9, (5, 5, 7, 7))
    assert best_match((0, 0, 2, 2), [far, near], 0.5) == near
    assert best_match((0, 0, 2, 2), [far], 0.5) is None
