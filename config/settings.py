import json


class Settings:
    DEFAULTS = {
        "photo": {
            "resolution": "1920x1080",
            "iso": "auto",
            "shutter_speed": "auto",
            "exposure": "auto",
            "brightness": 0,
            "contrast": 0,
            "dithering": "floyd_steinberg"
        },

        "video": {
            "resolution": "1920x1080",
            "framerate": 30,
            "iso": "auto",
            "shutter_speed": "auto",
            "exposure": "auto",
            "brightness": 0,
            "contrast": 0
        },

        "display": {
            "brightness": 100,
            "dithering": "floyd_steinberg"
        },

        "system": {
            "sound": True,
            "auto_shutdown": 0
        }
    }

    def __init__(self, path="config/camera.json"):
        self.path = path
        self.data = self.load()

    def load(self):

        try:
            with open(self.path, "r") as file:
                return json.load(file)

        except (FileNotFoundError, json.JSONDecodeError):
            return self.DEFAULTS.copy()

    def save(self):

        with open(self.path, "w") as file:
            json.dump(
                self.data,
                file,
                indent=4
            )
            
    def setPhotoRes
            