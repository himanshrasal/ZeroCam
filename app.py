
import queue

from hardware.display import Display
from hardware.buttons import Buttons
from hardware.camera import Camera
from hardware.pwmaudio import PwmAudio

from screens.mainMenu import MainMenu
from screens.cameraScreen import CameraScreen

class App:
    def __init__(self):
        self.display = Display()
        self.camera = Camera()
        self.mainMenu = MainMenu(self)
        self.cameraScreen = CameraScreen(self)

        self.currentScreen = self.mainMenu
        self.events = queue.Queue()

        self.buttons = Buttons(self)
        self.currentScreen.enter()
        self.currentScreen.update()
        
        self.audio = PwmAudio()

    def post_button(self, button):
        self.events.put(button)


    def run(self):
        import queue

        try:
            while True:
                screen = self.currentScreen
                live = screen.continuous_update

                try:
                    event = self.events.get(
                        timeout=1 / 20 if live else None
                    )

                    # Handle the button on the active screen.
                    getattr(self.currentScreen, event)()

                except queue.Empty:
                    pass

                # Always check the CURRENT screen after the event.
                screen = self.currentScreen

                if screen.continuous_update or getattr(screen, "dirty", False):
                    screen.update()

        except KeyboardInterrupt:
            pass
        finally:
            self.camera.exit()
