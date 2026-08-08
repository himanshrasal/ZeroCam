from luma.core.interface.serial import i2c
from luma.oled.device import ssd1306

class Display:
    WIDTH = 128
    HEIGHT = 64

    def __init__(self):
        # I2C bus 1
        # SDA = GPIO2
        # SCL = GPIO3
        self.bus = i2c(
            port=1,
            address=0x3C
        )

        self.device = ssd1306(
            self.bus,
            width=self.WIDTH,
            height=self.HEIGHT
        )

        self.clear()

    def clear(self):
        self.device.clear()

    def show(self, image):
        """Display a PIL image."""
        self.device.display(image)