from screens.screen import Screen
from PIL import Image, ImageDraw
from datetime import datetime

class CameraScreen(Screen):
    def __init__(self, app):
        self.app = app
        
    def enter(self):
        self.app.camera.configure_photo()
        self.app.camera.start()
        
    def exit(self):
        self.app.camera.stop()

    def update(self):
        frame = self.app.camera.capture_stream()

        # YUV420 contains the Y (brightness) plane first.
        frame = frame[:240, :320]

        image = Image.fromarray(frame)

        # Fit the entire 4:3 image into 128x64.
        image.thumbnail((128, 64))

        # OLED canvas
        canvas = Image.new("L", (128, 64), 0)

        # Center image
        x = (128 - image.width) // 2
        y = (64 - image.height) // 2

        canvas.paste(image, (x, y))

        # Dither
        image = canvas.convert(
            "1",
            dither=Image.Dither.FLOYDSTEINBERG
        )

        # UI overlay
        draw = ImageDraw.Draw(image)

        draw.text((2, 2), "PHOTO", fill=1)

        self.app.display.show(image)
    
    def shutter(self):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.app.camera.capture_photo(f"photos/photo_{timestamp}.jpg")