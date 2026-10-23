import RPi.GPIO as GPIO

SELECT = 12
SHUTTER = 21
UP = 5
DOWN = 6
LEFT = 20
RIGHT = 16

class Buttons:
    def __init__(self, app):
        self.app = app
        GPIO.setmode(GPIO.BCM)
        
        self.setupButtons(SHUTTER, self.shutter)
        self.setupButtons(UP, self.up)
        self.setupButtons(DOWN, self.down)
        self.setupButtons(LEFT, self.left)
        self.setupButtons(RIGHT, self.right)

        
    def setupButtons(self, pin, callback):
        GPIO.setup(pin, GPIO.IN, pull_up_down=GPIO.PUD_UP)
        
        GPIO.add_event_detect(pin, GPIO.FALLING, callback=callback, bouncetime=200)
        
        
    def shutter(self, channel):
        self.app.currentScreen.shutter()

    def up(self, channel):
        self.app.currentScreen.up()

    def down(self, channel):
        self.app.currentScreen.down()

    def left(self, channel):
        self.app.currentScreen.left()
        
    def right(self, channel):
        self.app.currentScreen.right()
        
