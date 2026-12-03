
import RPi.GPIO as GPIO
import threading
import time


class PwmAudio:
    def __init__(self, pin=18, duty=50):
        self.pin = pin
        self.duty = duty

        GPIO.setmode(GPIO.BCM)
        GPIO.setup(self.pin, GPIO.OUT)

        self.condition = threading.Condition()

        self.pending = None
        self.closed = False
        self.pwm = None

        self.worker = threading.Thread(
            target=self._worker,
            daemon=True
        )
        self.worker.start()

    def play(self, frequency, duration):
        self.play_sequence([(frequency, duration)])

    def play_sequence(self, tones):
        with self.condition:
            self.pending = list(tones)
            self.condition.notify()

    def stop(self):
        with self.condition:
            self.pending = []
            self.condition.notify()

    def _start_tone(self, frequency):
        self.pwm = GPIO.PWM(self.pin, frequency)
        self.pwm.start(self.duty)

    def _stop_tone(self):
        if self.pwm:
            self.pwm.stop()
            self.pwm = None

    def _worker(self):
        while True:
            # Wait for a sequence
            with self.condition:
                while self.pending is None and not self.closed:
                    self.condition.wait()

                if self.closed:
                    break

                tones = self.pending
                self.pending = None

            # Play the sequence outside the condition lock
            for frequency, duration in tones:

                with self.condition:
                    if self.closed or self.pending is not None:
                        break

                if frequency > 0:
                    self._start_tone(frequency)

                deadline = time.monotonic() + duration / 1000

                while True:
                    remaining = deadline - time.monotonic()

                    if remaining <= 0:
                        break

                    with self.condition:
                        if self.closed or self.pending is not None:
                            break

                        self.condition.wait(timeout=remaining)

                self._stop_tone()

                with self.condition:
                    if self.closed or self.pending is not None:
                        break

            self._stop_tone()

        self._stop_tone()

    def cleanup(self):
        with self.condition:
            self.closed = True
            self.condition.notify()

        self.worker.join()
        GPIO.cleanup(self.pin)

    def navigate(self):
        self.play(2000, 100)
