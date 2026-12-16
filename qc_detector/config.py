"""All settings for the inspection station. Change things here, not in the code."""
from pathlib import Path

# Folders
ROOT = Path(__file__).resolve().parent
DATA_IMAGES = ROOT / "data" / "raw" / "images"   # photos from the station
DATA_LABELS = ROOT / "data" / "raw" / "labels"   # YOLO labels made by make_labels.py
LABEL_CHECK = ROOT / "data" / "label_check"      # photos with the labels drawn on, to check
DATA_YOLO = ROOT / "data" / "yolo"               # train / val / test split
BOLT_TEST_CSV = ROOT / "dataset" / "bolt_test.csv"
MODELS = ROOT / "models"
MODEL_PT = MODELS / "holes_best.pt"
MODEL_NCNN = MODELS / "holes_best_ncnn_model"
RESULTS = ROOT / "results"
METRICS_JSON = RESULTS / "metrics.json"
INSPECTION_LOG = RESULTS / "inspections.csv"

# What we look for (for now only: does an M2 bolt fit through the hole)
CLASSES = ("hole_fit", "hole_no_fit")            # class id 0 and 1
HOLES_PER_MOUNT = 4
LIGHT = "back"                                   # light pad under the part: holes show up bright

# Camera (Camera Module 3, ~110 mm above the part) 
CAPTURE_SIZE = (2304, 1296)                      # half the sensor: ~0.03 mm per pixel
LENS_POSITION_DIOPTRE = 9.0                      # 1 / 0.110 m, fixed focus
WARMUP_S = 2.0                                   # let exposure settle before locking it

# GPIO (BCM numbers)
BUTTON_PIN = 17                                  # to GND, internal pull-up
GREEN_PIN = 22                                   # LEDs via 330 ohm to GND
YELLOW_PIN = 27
RED_PIN = 24

# Finding the holes in a backlit photo (make_labels.py)
# Check these on your first real photo: a 2.4 mm hole at ~0.03 mm/px is ~80 px.
BRIGHT_THRESHOLD = 200                           # grey value 0-255: brighter = light through
HOLE_DIAMETER_RANGE_PX = (40, 130)               # anything else is not a motor hole
HOLE_MIN_CIRCULARITY = 0.75                      # 1.0 = perfect circle
BOX_PADDING = 0.3                                # label box = hole + 30 % around it

# Data split (per coupon, so test coupons are never seen in training)
VAL_FRACTION = 0.15
TEST_FRACTION = 0.15
SPLIT_SEED = 0

# Training
YOLO_WEIGHTS = "yolo11n.pt"                      # COCO-pretrained nano model
IMGSZ = 960
EPOCHS = 100
BATCH = 8
PATIENCE = 30                                    # stop when val stops improving

# Decision
DETECT_CONF = 0.10                               # boxes below this are ignored
IOU_MATCH = 0.5                                  # box counts as that hole above this overlap
MAX_ESCAPES_VAL = 0                              # no_fit holes allowed to pass on val
THRESHOLD_GRID = (0.10, 0.95, 0.01)              # start, stop, step for the threshold search
