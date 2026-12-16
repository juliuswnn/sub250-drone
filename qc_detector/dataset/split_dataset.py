"""Step 3: split the labelled photos into train / val / test, per PART.

All photos of one coupon end up in the same split. 
So the test set only holds coupons the model has never seen.

Run on the Mac:  python3 -m dataset.split_dataset
"""
import json
import random
import shutil

import yaml

import config as cfg
from station.naming import part_id_from_name


def group_by_part(image_paths) -> dict[str, list]:
    """part_id -> its photos."""
    parts = {}
    for path in image_paths:
        parts.setdefault(part_id_from_name(path), []).append(path)
    return parts


def split_parts(part_ids: list[str], val_fraction: float, test_fraction: float,
                seed: int) -> dict[str, list[str]]:
    """Shuffle the parts once (fixed seed), then cut: test, val, rest = train."""
    shuffled = sorted(part_ids)
    random.Random(seed).shuffle(shuffled)
    n_test = max(1, round(len(shuffled) * test_fraction))
    n_val = max(1, round(len(shuffled) * val_fraction))
    return {
        "test": shuffled[:n_test],
        "val": shuffled[n_test:n_test + n_val],
        "train": shuffled[n_test + n_val:],
    }


def main() -> None:
    labelled = []
    for path in sorted(cfg.DATA_IMAGES.glob("*.jpg")):
        if (cfg.DATA_LABELS / f"{path.stem}.txt").exists():
            labelled.append(path)
    if not labelled:
        raise SystemExit("No labelled photos. Run dataset.make_labels first.")

    parts = group_by_part(labelled)
    splits = split_parts(list(parts), cfg.VAL_FRACTION, cfg.TEST_FRACTION, cfg.SPLIT_SEED)

    if cfg.DATA_YOLO.exists():
        shutil.rmtree(cfg.DATA_YOLO)
    summary = {}
    for split, part_ids in splits.items():
        image_dir = cfg.DATA_YOLO / split / "images"
        label_dir = cfg.DATA_YOLO / split / "labels"
        image_dir.mkdir(parents=True)
        label_dir.mkdir(parents=True)
        n_images = 0
        for part_id in part_ids:
            for path in parts[part_id]:
                shutil.copy2(path, image_dir / path.name)
                shutil.copy2(cfg.DATA_LABELS / f"{path.stem}.txt", label_dir / f"{path.stem}.txt")
                n_images += 1
        summary[split] = {"parts": part_ids, "images": n_images}
        print(f"{split:5s}: {len(part_ids):3d} parts, {n_images:4d} photos")

    names = {}
    for class_id, name in enumerate(cfg.CLASSES):
        names[class_id] = name
    dataset = {"path": str(cfg.DATA_YOLO), "train": "train/images", "val": "val/images",
               "test": "test/images", "names": names}
    (cfg.DATA_YOLO / "dataset.yaml").write_text(yaml.safe_dump(dataset, sort_keys=False))
    (cfg.DATA_YOLO / "split.json").write_text(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
