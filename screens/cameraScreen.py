from screens.screen import Screen
from PIL import Image, ImageDraw, ImageFont

font = ImageFont.truetype(
    "assets/fonts/CloisterBlackLight.ttf",
    16
)

titleFont = ImageFont.truetype(
    "assets/fonts/CloisterBlackLight.ttf",
    20
    )

class CameraScreen(Screen):
    continuous_update = True
    
    def __init__(self, app):
        self.app = app
        
        self.selected = 0
        self.items = ("Camera",
                      "Grid",
                      "Flash")

        self.gridOn = False
        
    def update(self):
        frame = self.app.camera.capture_stream()

        viewfinder = self.create_viewfinder(frame)

        canvas = Image.new("1", (128, 64), 0)

        viewfinderx = 4
        viewfindery = 0

        canvas.paste(viewfinder, (viewfinderx, viewfindery))

        draw = ImageDraw.Draw(canvas)

        if self.gridOn:
            self.draw_grid(
                draw,
                viewfinderx,
                viewfindery,
                viewfinder.width,
                viewfinder.height
            )

        self.ui(canvas)

        self.app.display.show(canvas)
    
        
    def ui(self, canvas):
        label = Image.new("1", (64, 20), 0)
        labelDraw = ImageDraw.Draw(label)
        
        labelDraw.text((32,10), f"{self.items[self.selected]}", fill=1, font=titleFont, anchor="mm")
        
        label = label.rotate(90, expand=True)
        canvas.paste(label,(128-30, 0))
        
    def create_viewfinder(self, frame):
        frame = frame[:240, :320]

        image = Image.fromarray(frame)
        image.thumbnail((85, 64))

        return image.convert(
            "1",
            dither=Image.Dither.FLOYDSTEINBERG
        )
        
    def draw_grid(self, draw, x, y, w, h):
        draw.line((x + w // 3, y, x + w // 3, y + h), fill=1)
        draw.line((x + 2 * w // 3, y, x + 2 * w // 3, y + h), fill=1)

        draw.line((x, y + h // 3, x + w, y + h // 3), fill=1)
        draw.line((x, y + 2 * h // 3, x + w, y + 2 * h // 3), fill=1)
        
    def enter(self):
        self.app.camera.configure_photo()
        self.app.camera.start()
        
    def exit(self):
        self.app.camera.stop()
        
    def shutter(self):
        self.app.camera.capture_photo()
        
    def up(self):
        self.selected = (self.selected-1) % len(self.items)
        
    def down(self):
        self.selected = (self.selected+1) % len(self.items)
        
    def left(self):
        self.exit()
        self.app.currentScreen = self.app.mainMenu
        self.app.currentScreen.enter()
        
    def right(self):
        match(self.items[self.selected]):
            case "Camera":
                self.app.camera.capture_photo()
            case "Grid":
                self.gridOn = not self.gridOn
            case "Flash":
                pass