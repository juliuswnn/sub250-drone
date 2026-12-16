"""Step 7: the station in use. Button -> photo -> model -> LED, one coupon at a time.

    green  = all 4 holes fit
    red    = at least one hole doesn't fit (the terminal says which)
    yellow = a hole not found, or the model isn't sure: a person checks

Uses the threshold from results/metrics.json, so the Pi decides exactly the way
the numbers in evaluate.py were measured. Every inspection is logged.

Run on the Pi, from the qc_detector folder:  python3 -m station.inspect
"""
import csv
import json
from datetime import datetime

import numpy as np
from ultralytics import YOLO

import config as cfg
from dataset.hole_finder import order_clockwise
from model.decision import coupon_verdict, detections_to_verdicts, keep_detections
from station.camera import start_camera
from station.io_board import StationIO
from station.naming import is_valid_part_id

LED_FOR_VERDICT = {"PASS": "green", "REJECT": "red", "DOUBT": "yellow"}


def detect(model: YOLO, cam) -> list:
    """Take one photo and return the detections."""
    frame = cam.capture_array("main")
    # Picamera2's default 'BGR888' gives pixels in R,G,B order; YOLO wants B,G,R.
    image = np.ascontiguousarray(frame[:, :, 2::-1])
    result = model.predict(image, conf=cfg.DETECT_CONF, imgsz=cfg.IMGSZ,
                           agnostic_nms=True, verbose=False)[0]
    detections = []
    boxes = result.boxes
    for class_id, confidence, box in zip(boxes.cls.tolist(), boxes.conf.tolist(),
                                         boxes.xyxyn.tolist()):
        detections.append((int(class_id), float(confidence), tuple(box)))
    return keep_detections(detections, cfg.DETECT_CONF)


def number_detections(detections: list) -> list:
    """Same numbering as the bolt test: 1 = top left, then clockwise."""
    by_centre = {}
    for detection in detections:
        x1, y1, x2, y2 = detection[2]
        centre = ((x1 + x2) / 2, (y1 + y2) / 2, 0.0)
        by_centre[centre] = detection
    numbered = []
    for centre in order_clockwise(list(by_centre)):
        numbered.append(by_centre[centre])
    return numbered


def inspect_coupon(model: YOLO, cam, io: StationIO, threshold: float):
    """One photo -> coupon verdict + a list of problems for the terminal."""
    print("  press the button")
    io.show("yellow")
    io.wait_for_press()
    io.all_off()

    detections = number_detections(detect(model, cam))
    hole_verdicts = detections_to_verdicts(detections, threshold)
    problems = []
    if len(hole_verdicts) != cfg.HOLES_PER_MOUNT:
        problems.append(f"found {len(hole_verdicts)} holes")
    for number, verdict in enumerate(hole_verdicts, start=1):
        if verdict != "fit":
            problems.append(f"hole {number}: {verdict}")
    return coupon_verdict(hole_verdicts, cfg.HOLES_PER_MOUNT), problems


def main() -> None:
    threshold = json.loads(cfg.METRICS_JSON.read_text())["threshold"]
    model = YOLO(str(cfg.MODEL_NCNN), task="detect")
    io = StationIO()
    cam = start_camera()
    cfg.RESULTS.mkdir(exist_ok=True)
    new_log = not cfg.INSPECTION_LOG.exists()
    print(f"Threshold {threshold:.2f}. Empty coupon id stops.")

    try:
        with cfg.INSPECTION_LOG.open("a", newline="") as file:
            log = csv.writer(file)
            if new_log:
                log.writerow(["time", "part_id", "verdict", "problems"])
            while True:
                part_id = input("\nCoupon id: ").strip()
                if part_id == "":
                    break
                if not is_valid_part_id(part_id):
                    print("Only letters and digits please.")
                    continue
                verdict, problems = inspect_coupon(model, cam, io, threshold)
                io.show(LED_FOR_VERDICT[verdict])
                print(f"  {verdict}")
                for problem in problems:
                    print(f"    {problem}")
                stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
                log.writerow([stamp, part_id, verdict, "; ".join(problems)])
                file.flush()
    finally:
        cam.stop()
        io.all_off()


if __name__ == "__main__":
    main()
