"""How a detection becomes a verdict. Used by evaluate.py AND station/inspect.py,
so the Pi decides exactly the way the numbers were measured.

Per hole:   no_fit box               -> "no_fit"
            fit box, conf >= thr      -> "fit"
            fit box, conf <  thr      -> "doubt"   (a person looks)
Per coupon: any no_fit                -> REJECT
            not 4 holes, or a doubt   -> DOUBT
            else                      -> PASS
"""
import config as cfg

NO_FIT_CLASS = cfg.CLASSES.index("hole_no_fit")

Box = tuple[float, float, float, float]          # x1, y1, x2, y2
Detection = tuple[int, float, Box]               # class id, confidence, box


def iou(a: Box, b: Box) -> float:
    """Overlap / union of two boxes, 0-1."""
    width = max(0.0, min(a[2], b[2]) - max(a[0], b[0]))
    height = max(0.0, min(a[3], b[3]) - max(a[1], b[1]))
    overlap = width * height
    union = (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - overlap
    if union <= 0:
        return 0.0
    return overlap / union


def hole_verdict(class_id: int, confidence: float, threshold: float) -> str:
    if class_id == NO_FIT_CLASS:
        return "no_fit"
    if confidence >= threshold:
        return "fit"
    return "doubt"


def coupon_verdict(hole_verdicts: list[str], expected_holes: int) -> str:
    if "no_fit" in hole_verdicts:
        return "REJECT"
    if len(hole_verdicts) != expected_holes or "doubt" in hole_verdicts:
        return "DOUBT"
    return "PASS"


def keep_detections(detections: list[Detection], floor: float) -> list[Detection]:
    """Drop boxes the model itself barely believes in."""
    kept = []
    for detection in detections:
        if detection[1] >= floor:
            kept.append(detection)
    return kept


def detections_to_verdicts(detections: list[Detection], threshold: float) -> list[str]:
    verdicts = []
    for class_id, confidence, _ in detections:
        verdicts.append(hole_verdict(class_id, confidence, threshold))
    return verdicts


def best_match(truth_box: Box, detections: list[Detection], iou_min: float):
    """The detection that overlaps this labelled hole most, or None if nothing does."""
    best = None
    best_iou = iou_min
    for detection in detections:
        overlap = iou(truth_box, detection[2])
        if overlap >= best_iou:
            best = detection
            best_iou = overlap
    return best
