
from screens.screen import Screen
from PIL import Image, ImageDraw, ImageFont
from hardware.tones import TONES

font = ImageFont.truetype("assets/fonts/CloisterBlackLight.ttf", 16)
titleFont = ImageFont.truetype("assets/fonts/CloisterBlackLight.ttf", 20)


class MainMenu(Screen):
    def __init__(self, app):
        self.app = app
        self.selected = 0
        self.scroll = 0
        self.visible_rows = 3
        self.dirty = True

        self.items = [
            "Camera",
            "Video",
            "Settings",
            "0",
            "1",
            "2",
            "3"
        ]

    def enter(self):
        self.dirty = True

    def update(self):
        if not self.dirty:
            return

        image = Image.new("1", (128, 64), 0)
        draw = ImageDraw.Draw(image)

        visible_count = min(self.visible_rows, len(self.items) - self.scroll)
        row_height = 15
        start_y = (64 - visible_count * row_height) // 2

        for row in range(visible_count):
            index = self.scroll + row
            item = self.items[index]

            y = start_y + row * row_height
            text = "{ " + item + " }" if index == self.selected else item

            draw.text((0, y), text, fill=1, font=font)

        # Title label
        label = Image.new("1", (64, 20), 0)
        label_draw = ImageDraw.Draw(label)
        label_draw.text(
            (32, 10), "Root",
            fill=1, font=titleFont, anchor="mm"
        )
        label = label.rotate(90, expand=True)
        image.paste(label, (108, 0))

        self.app.display.show(image)
        self.dirty = False

    def move_selection(self, direction):
        self.selected = (
            self.selected + direction
        ) % len(self.items)

        # Scroll down if selection passes the visible window.
        if self.selected >= self.scroll + self.visible_rows:
            self.scroll = self.selected - self.visible_rows + 1

        # Scroll up if selection moves above the visible window.
        elif self.selected < self.scroll:
            self.scroll = self.selected

        self.dirty = True

    def up(self):
        self.app.audio.play_sequence(TONES["navigate"])
        self.move_selection(-1)

    def down(self):
        self.app.audio.play_sequence(TONES["navigate"])
        self.move_selection(1)

    def shutter(self):
        self.right()

    def right(self):
        match self.items[self.selected]:
            case "Camera":
                self.app.currentScreen = self.app.cameraScreen
                self.app.currentScreen.enter()

            case "Video":
                pass

            case "Settings":
                pass
    def left(self):
        self.app.audio.play_sequence(TONES["error"])
