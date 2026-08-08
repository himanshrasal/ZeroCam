from hardware.display import Display
from hardware.buttons import Buttons
from hardware.camera import Camera

from screens.mainMenu import MainMenu
from screens.cameraScreen import CameraScreen

class App:
    
    def __init__(self):
        self.display = Display()
        self.buttons = Buttons(self)
        self.camera = Camera()
        
        self.mainMenu = MainMenu(self)
        self.cameraScreen = CameraScreen(self)
        self.currentScreen = self.mainMenu
        
        
        self.currentScreen.enter()
    
    def run(self):
        while True:
             self.currentScreen.update()
