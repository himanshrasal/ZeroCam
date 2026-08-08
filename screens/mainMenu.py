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

class MainMenu(Screen):
    def __init__(self, app):
        self.app = app
        self.selected = 0
        self.scroll = 0
        
        self.items = ["Camera",
                      "Video",
                      "Settings"]
        
    def enter(self):
        self.draw()
    
    def draw(self):
        image = Image.new("1", (128, 64), 0)
        draw = ImageDraw.Draw(image)
                
        for i in range(len(self.items)):
            if(i == self.selected):
                draw.text((0,i*18), "{ " + self.items[i] + " }", fill=1, font=font)
            else:
                draw.text((0,i*18), self.items[i], fill=1, font=font)
        
        #title label
        label = Image.new("1", (64, 20), 0)
        labelDraw = ImageDraw.Draw(label)
        labelDraw.text((32,10), "Root", fill=1, font=titleFont, anchor="mm")
        label = label.rotate(90, expand=True)
        
        image.paste(label, (128-20,0))

        self.app.display.show(image)
    
    def shutter(self):
        match(self.items[self.selected]):
            case "Camera":
                self.app.currentScreen = self.app.cameraScreen
                self.app.currentScreen.enter()
    
    def up(self):
        self.selected = (self.selected -1) % len(self.items)
        self.draw()
        
    def down(self):
        self.selected = (self.selected +1) % len(self.items)
        self.draw()
    
    