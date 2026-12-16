"""Step 5: choose the threshold on VAL, then measure once on TEST.

Escape = a hole that does NOT fit, but the station says "fit". That is the
mistake that matters, so the threshold is the
lowest one that lets at most MAX_ESCAPES_VAL escapes through on val. Lowest,
because a higher threshold only sends more good holes to "doubt".

The test set is never used to choose anything.
Writes results/metrics.json, results/confusion_matrix.png, results/pitch.md.

Run on the Mac:  python3 -m model.evaluate
"""
import json

import matplotlib
import numpy as np
from ultralytics import YOLO

import config as cfg
from model.decision import (NO_FIT_CLASS, best_match, coupon_verdict, detections_to_verdicts,
                            hole_verdict, keep_detections)

matplotlib.use("Agg")
import matplotlib.pyplot as plt

TRUTHS = ("fit", "no_fit")
VERDICTS = ("fit", "no_fit", "doubt")


# Loading

def read_truth_boxes(label_path) -> list[tuple[int, tuple]]:
    """YOLO label file -> [(class id, (x1, y1, x2, y2))], normalised 0-1."""
    boxes = []
    for line in label_path.read_text().splitlines():
        class_id, x, y, w, h = line.split()
        x, y, w, h = float(x), float(y), float(w), float(h)
        boxes.append((int(class_id), (x - w / 2, y - h / 2, x + w / 2, y + h / 2)))
    return boxes


def load_split(model: YOLO, split: str) -> list[dict]:
    """Every photo of a split with its truth and its detections (run the model once)."""
    items = []
    for image in sorted((cfg.DATA_YOLO / split / "images").glob("*.jpg")):
        result = model.predict(str(image), conf=cfg.DETECT_CONF, imgsz=cfg.IMGSZ,
                               agnostic_nms=True, verbose=False)[0]
        detections = []
        boxes = result.boxes
        for class_id, confidence, box in zip(boxes.cls.tolist(), boxes.conf.tolist(),
                                             boxes.xyxyn.tolist()):
            detections.append((int(class_id), float(confidence), tuple(box)))
        items.append({
            "truth": read_truth_boxes(cfg.DATA_YOLO / split / "labels" / f"{image.stem}.txt"),
            "detections": keep_detections(detections, cfg.DETECT_CONF),
        })
    return items


# Scoring

def score(items: list[dict], threshold: float) -> dict:
    """Per hole: truth x verdict. Per coupon: verdict, the same way the Pi decides."""
    table = {}
    for truth in TRUTHS:
        table[truth] = {}
        for verdict in VERDICTS:
            table[truth][verdict] = 0

    coupons = {"bad": 0, "bad_passed": 0, "good": 0, "good_passed": 0, "good_rejected": 0}
    for item in items:
        coupon_is_bad = False
        for class_id, box in item["truth"]:
            if class_id == NO_FIT_CLASS:
                truth = "no_fit"
                coupon_is_bad = True
            else:
                truth = "fit"
            match = best_match(box, item["detections"], cfg.IOU_MATCH)
            if match is None:
                verdict = "doubt"                 # hole not found: a person looks
            else:
                verdict = hole_verdict(match[0], match[1], threshold)
            table[truth][verdict] += 1

        hole_verdicts = detections_to_verdicts(item["detections"], threshold)
        verdict = coupon_verdict(hole_verdicts, cfg.HOLES_PER_MOUNT)
        if coupon_is_bad:
            coupons["bad"] += 1
            if verdict == "PASS":
                coupons["bad_passed"] += 1
        else:
            coupons["good"] += 1
            if verdict == "PASS":
                coupons["good_passed"] += 1
            if verdict == "REJECT":
                coupons["good_rejected"] += 1

    no_fit_holes = table["no_fit"]["fit"] + table["no_fit"]["no_fit"] + table["no_fit"]["doubt"]
    fit_holes = table["fit"]["fit"] + table["fit"]["no_fit"] + table["fit"]["doubt"]
    return {
        "threshold": round(threshold, 3),
        "photos": len(items),
        "holes": no_fit_holes + fit_holes,
        "no_fit_holes": no_fit_holes,
        "escapes": table["no_fit"]["fit"],
        "caught": no_fit_holes - table["no_fit"]["fit"],
        "false_alarms": table["fit"]["no_fit"],
        "doubts": table["fit"]["doubt"] + table["no_fit"]["doubt"],
        "table": table,
        "coupons": coupons,
    }


def choose_threshold(val_items: list[dict]) -> float:
    """Lowest threshold with at most MAX_ESCAPES_VAL escapes on val."""
    start, stop, step = cfg.THRESHOLD_GRID
    for threshold in np.arange(start, stop + step / 2, step):
        if score(val_items, float(threshold))["escapes"] <= cfg.MAX_ESCAPES_VAL:
            return float(threshold)
    return stop


# Output

def plot_table(table: dict, path) -> None:
    grid = np.zeros((len(TRUTHS), len(VERDICTS)), dtype=int)
    for row, truth in enumerate(TRUTHS):
        for col, verdict in enumerate(VERDICTS):
            grid[row, col] = table[truth][verdict]

    fig, ax = plt.subplots(figsize=(5, 3.2))
    ax.imshow(grid, cmap="Blues")
    ax.set_xticks(range(len(VERDICTS)), VERDICTS)
    ax.set_yticks(range(len(TRUTHS)), TRUTHS)
    ax.set_xlabel("Station says")
    ax.set_ylabel("Bolt test says")
    for row in range(len(TRUTHS)):
        for col in range(len(VERDICTS)):
            ax.text(col, row, grid[row, col], ha="center", va="center")
    ax.set_title("Test set, per hole")
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def pitch_text(n_images: int, n_holes: int, test: dict) -> str:
    if test["no_fit_holes"] > 0:
        caught = f"{test['caught'] / test['no_fit_holes']:.0%}"
    else:
        caught = "n/a (no bad holes in test)"
    return (f"I labelled {n_images} images ({n_holes} holes, truth from a bolt test) and "
            f"fine-tuned a pretrained YOLO nano detector that finds every motor hole and "
            f"decides if an M2 bolt fits. On {test['photos']} test images of coupons it had never "
            f"seen, it caught {caught} of the holes that don't fit "
            f"({test['caught']}/{test['no_fit_holes']}) with {test['false_alarms']} false alarms "
            f"and {test['doubts']} holes sent to a person.")


def main() -> None:
    model = YOLO(str(cfg.MODEL_PT))
    val = load_split(model, "val")
    test = load_split(model, "test")
    n_train = len(list((cfg.DATA_YOLO / "train" / "images").glob("*.jpg")))

    threshold = choose_threshold(val)
    val_score = score(val, threshold)
    test_score = score(test, threshold)

    n_images = n_train + len(val) + len(test)
    n_holes = n_images * cfg.HOLES_PER_MOUNT
    cfg.RESULTS.mkdir(exist_ok=True)
    metrics = {"threshold": threshold, "max_escapes_val": cfg.MAX_ESCAPES_VAL,
               "images": n_images, "val": val_score, "test": test_score}
    cfg.METRICS_JSON.write_text(json.dumps(metrics, indent=2))
    plot_table(test_score["table"], cfg.RESULTS / "confusion_matrix.png")
    pitch = pitch_text(n_images, n_holes, test_score)
    (cfg.RESULTS / "pitch.md").write_text(f"{pitch}\n\n![per hole](confusion_matrix.png)\n")

    print(pitch)
    print(f"\nThreshold {threshold:.2f} | test: escapes {test_score['escapes']},"
          f" false alarms {test_score['false_alarms']}, doubts {test_score['doubts']}")
    print(f"Coupons (test): {test_score['coupons']}")


if __name__ == "__main__":
    main()
