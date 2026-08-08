from picamera2 import Picamera2
from picamera2.encoders import H264Encoder

class Camera:

    PHOTO_SIZE = (2592, 1944)
    VIDEO_SIZE = (1920, 1080)

    PHOTO_PREVIEW_SIZE = (320, 240)
    VIDEO_PREVIEW_SIZE = (320, 180)

    FPS = 30
    DITHERING = True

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
            }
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
            }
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

    def capture_photo(self, path):
        self.cam.capture_file(path)

    def start_recording(self, path):
        self.encoder = H264Encoder(bitrate=10_000_000)

        self.cam.start_recording(
            self.encoder,
            path
        )

    def stop_recording(self):
        self.cam.stop_recording()
        self.encoder = None

    def exit(self):
        self.stop()
        self.cam.close()