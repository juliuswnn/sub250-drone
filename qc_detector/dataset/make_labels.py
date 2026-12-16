"""Step 2: turn photos + bolt test into YOLO labels, without drawing boxes by hand.

For every photo: find the 4 holes (hole_finder.py), number them clockwise from
top left, look up each hole in bolt_test.csv and write one label line per hole:
    class x_centre y_centre width height      (class 0 = hole_fit, 1 = hole_no_fit)

Photos where not exactly 4 holes are found, or holes missing from the bolt test,
are skipped and listed. Every labelled photo is also saved with the boxes drawn
on it in data/label_check/: look through those before training.

Run on the Mac, from the qc_detector folder:  python3 -m dataset.make_labels
"""
import cv2

import config as cfg
from dataset.bolt_test import read_bolt_test
from dataset.hole_finder import find_holes, order_clockwise, yolo_box
from station.naming import part_id_from_name

FIT_CLASS = cfg.CLASSES.index("hole_fit")
NO_FIT_CLASS = cfg.CLASSES.index("hole_no_fit")
BOX_COLOURS = {FIT_CLASS: (0, 200, 0), NO_FIT_CLASS: (0, 0, 230)}    # BGR: green, red


def label_lines(holes, truth, part_id: str, width: int, height: int):
    """One YOLO line per hole, or None if a hole is not in the bolt test."""
    lines = []
    classes = []
    for number, hole in enumerate(holes, start=1):
        key = (part_id, number)
        if key not in truth:
            return None, None
        if truth[key]:
            class_id = FIT_CLASS
        else:
            class_id = NO_FIT_CLASS
        x, y, w, h = yolo_box(hole, width, height)
        lines.append(f"{class_id} {x:.6f} {y:.6f} {w:.6f} {h:.6f}")
        classes.append(class_id)
    return lines, classes


def draw_check(image, holes, classes, path) -> None:
    """Save the photo with numbered boxes, green = fit, red = no fit."""
    for number, (hole, class_id) in enumerate(zip(holes, classes), start=1):
        x, y, radius = hole
        half = int(radius * (1.0 + cfg.BOX_PADDING))
        corner_1 = (int(x) - half, int(y) - half)
        corner_2 = (int(x) + half, int(y) + half)
        cv2.rectangle(image, corner_1, corner_2, BOX_COLOURS[class_id], 3)
        cv2.putText(image, str(number), (corner_1[0], corner_1[1] - 8),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.2, BOX_COLOURS[class_id], 3)
    cv2.imwrite(str(path), image)


def main() -> None:
    truth = read_bolt_test(cfg.BOLT_TEST_CSV)
    cfg.DATA_LABELS.mkdir(parents=True, exist_ok=True)
    cfg.LABEL_CHECK.mkdir(parents=True, exist_ok=True)

    labelled = 0
    skipped = []
    for path in sorted(cfg.DATA_IMAGES.glob(f"*_{cfg.LIGHT}_*.jpg")):
        image = cv2.imread(str(path))
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        holes = find_holes(gray)
        if len(holes) != cfg.HOLES_PER_MOUNT:
            skipped.append(f"{path.name}: found {len(holes)} holes")
            continue

        holes = order_clockwise(holes)
        height, width = gray.shape
        lines, classes = label_lines(holes, truth, part_id_from_name(path), width, height)
        if lines is None:
            skipped.append(f"{path.name}: not (fully) in the bolt test")
            continue

        (cfg.DATA_LABELS / f"{path.stem}.txt").write_text("\n".join(lines) + "\n")
        draw_check(image, holes, classes, cfg.LABEL_CHECK / path.name)
        labelled += 1

    print(f"Labelled {labelled} photos -> {cfg.DATA_LABELS}")
    print(f"Check them in {cfg.LABEL_CHECK}")
    if skipped:
        print(f"Skipped {len(skipped)}:")
        for reason in skipped:
            print(f"  {reason}")


if __name__ == "__main__":
    main()
