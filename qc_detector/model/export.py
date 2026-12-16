"""Step 6: convert the model to NCNN, the fast format for the Pi's ARM processor.

Copy models/holes_best_ncnn_model/ and results/metrics.json to the Pi afterwards.

Run on the Mac:  python3 -m model.export
"""
from ultralytics import YOLO

import config as cfg


def main() -> None:
    model = YOLO(str(cfg.MODEL_PT))
    model.export(format="ncnn", imgsz=cfg.IMGSZ)
    print(f"Exported next to {cfg.MODEL_PT.name}: copy {cfg.MODEL_NCNN.name}/ to the Pi.")


if __name__ == "__main__":
    main()
