"""Step 1: photograph coupons on the station, one photo each.

Type the coupon id (e.g. C_23_5), put it in the mold , press the button.
Yellow LED = waiting for the button. Green blink = photo saved.

Run on the Pi, from the qc_detector folder:  python3 -m station.capture
"""
from datetime import datetime

import config as cfg
from station.camera import start_camera
from station.io_board import StationIO
from station.naming import is_valid_part_id, photo_name


def ask_part_id() -> str:
    """Ask until a valid id. Empty = stop."""
    while True:
        text = input("\nCoupon id (empty to stop): ").strip()
        if text == "" or is_valid_part_id(text):
            return text
        print("Use C_<diameter>_<number> for a coupon (e.g. C_23_5)"
              " or d_<drone>_<arm> for a drone arm (e.g. d_01_03).")


def capture_coupon(cam, io: StationIO, part_id: str) -> None:
    """Wait for the button, take one photo."""
    print("  press the button")
    io.show("yellow")
    io.wait_for_press()
    io.all_off()

    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    path = cfg.DATA_IMAGES / photo_name(part_id, cfg.LIGHT, stamp)
    cam.capture_file(str(path))
    io.blink("green")
    print(f"  saved {path.name}")


def main() -> None:
    cfg.DATA_IMAGES.mkdir(parents=True, exist_ok=True)
    io = StationIO()
    cam = start_camera()
    print("One photo per coupon, light pad on.")

    try:
        while True:
            part_id = ask_part_id()
            if part_id == "":
                break
            capture_coupon(cam, io, part_id)
    finally:
        cam.stop()
        io.all_off()


if __name__ == "__main__":
    main()
