"""Push button and the three LEDs on the breadboard."""
from gpiozero import LED, Button

import config as cfg


class StationIO:
    """Button in, green / yellow / red out."""

    def __init__(self) -> None:
        self.button = Button(cfg.BUTTON_PIN, pull_up=True)
        self.leds = {
            "green": LED(cfg.GREEN_PIN),
            "yellow": LED(cfg.YELLOW_PIN),
            "red": LED(cfg.RED_PIN),
        }

    def wait_for_press(self) -> None:
        self.button.wait_for_press()
        self.button.wait_for_release()      # one press = one photo

    def show(self, colour: str) -> None:
        """Only this LED on."""
        self.all_off()
        self.leds[colour].on()

    def blink(self, colour: str, times: int = 2) -> None:
        self.leds[colour].blink(on_time=0.2, off_time=0.1, n=times, background=False)

    def all_off(self) -> None:
        for led in self.leds.values():
            led.off()
