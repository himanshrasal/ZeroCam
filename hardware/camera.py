from picamera2 import Picamera2
from picamera2.encoders import H264Encoder
from pathlib import Path
from datetime import datetime
from libcamera import Transform

class Camera:

    PHOTO_SIZE = (2592, 1944)
    VIDEO_SIZE = (1920, 1080)

    PHOTO_PREVIEW_SIZE = (320, 240)
    VIDEO_PREVIEW_SIZE = (320, 180)

    FPS = 30
    DITHERING = True
    
    PHOTO_PATH = "Captures/Photos"
    VIDEO_PATH = "Captures/Videos"
    
    capturing = False

    def __init__(self):
        self.cam = Picamera2()
        self.config = None
        self.encoder = None
        

    def configure_photo(self):
        self.stop()

        self.config = self.cam.create_still_configuration(
            main={
                "size": self.PHOTO_SIZE,
                "format": "RGB888"
            },
            lores={
                "size": self.PHOTO_PREVIEW_SIZE,
                "format": "YUV420"
            },
            transform=Transform(hflip=True, vflip=True)
        )

        self.cam.configure(self.config)

    def configure_video(self):
        self.stop()

        self.config = self.cam.create_video_configuration(
            main={
                "size": self.VIDEO_SIZE,
                "format": "RGB888"
            },
            lores={
                "size": self.VIDEO_PREVIEW_SIZE,
                "format": "YUV420"
            },
            transform=Transform(hflip=True, vflip=True)
        )

        self.cam.configure(self.config)

    def start(self):
        self.cam.start()

    def stop(self):
        if self.encoder is not None:
            self.stop_recording()

        self.cam.stop()

    def capture_stream(self):
        return self.cam.capture_array("lores")

    def capture_photo(self):
        if not self.capturing:
            self.capturing = True

            try:
                folder = Path(self.PHOTO_PATH)
                folder.mkdir(parents=True, exist_ok=True)

                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                path = folder / f"photo_{timestamp}.jpg"

                self.cam.capture_file(str(path))

            finally:
                self.capturing = False


    def start_recording(self):
        if self.encoder is not None:
            return

        Path(self.VIDEO_PATH).mkdir(parents=True, exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        path = Path(self.VIDEO_PATH) / f"video_{timestamp}.h264"

        self.encoder = H264Encoder(bitrate=10_000_000)

        try:
            self.cam.start_recording(self.encoder, str(path))
        except Exception:
            self.encoder = None
            raise


    def stop_recording(self):
        if self.encoder is not None:
            self.cam.stop_recording()
            self.encoder = None

    def exit(self):
        self.stop()
        self.cam.close()