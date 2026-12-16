"""Step 4: fine-tune a pretrained YOLO nano on the hole photos.

Starts from COCO weights, only fine-tuning
happens here.

Run on the Mac:  python3 -m model.train
"""
import shutil

import torch
from ultralytics import YOLO

import config as cfg


def pick_device() -> str:
    if torch.cuda.is_available():
        return "0"
    if torch.backends.mps.is_available():
        return "mps"
    return "cpu"


def main() -> None:
    model = YOLO(cfg.YOLO_WEIGHTS)
    model.train(
        data=str(cfg.DATA_YOLO / "dataset.yaml"),
        epochs=cfg.EPOCHS,
        imgsz=cfg.IMGSZ,
        batch=cfg.BATCH,
        patience=cfg.PATIENCE,
        device=pick_device(),
        project=str(cfg.ROOT / "runs"),
        name="holes",
        exist_ok=True,
        seed=0,
        fliplr=0.0, flipud=0.0, degrees=3, translate=0.05, scale=0.1,
        hsv_h=0.0, hsv_s=0.0, hsv_v=0.2, mosaic=0.0,
    )
    cfg.MODELS.mkdir(exist_ok=True)
    shutil.copy2(model.trainer.save_dir / "weights" / "best.pt", cfg.MODEL_PT)
    print(f"Saved {cfg.MODEL_PT}")


if __name__ == "__main__":
    main()
