"""Camera Module 3 with fixed focus, exposure and white balance.

Every photo in a session is taken under exactly the same settings, so the model
learns holes and not lighting differences.
"""
import time

from libcamera import controls
from picamera2 import Picamera2

import config as cfg


def start_camera() -> Picamera2:
    """Open the camera, set fixed focus and lock exposure + white balance."""
    cam = Picamera2()
    cam.configure(cam.create_still_configuration(main={"size": cfg.CAPTURE_SIZE}))
    cam.start()
    cam.set_controls({"AfMode": controls.AfModeEnum.Manual,
                      "LensPosition": cfg.LENS_POSITION_DIOPTRE})
    lock_exposure(cam)
    return cam


def lock_exposure(cam: Picamera2) -> None:
    """Let auto exposure settle once, then freeze it at those values."""
    time.sleep(cfg.WARMUP_S)
    metadata = cam.capture_metadata()
    cam.set_controls({
        "AeEnable": False,
        "AwbEnable": False,
        "ExposureTime": metadata["ExposureTime"],
        "AnalogueGain": metadata["AnalogueGain"],
        "ColourGains": metadata["ColourGains"],
    })
    print(f"Camera locked: exposure {metadata['ExposureTime']} us,"
          f" gain {metadata['AnalogueGain']:.2f}")
