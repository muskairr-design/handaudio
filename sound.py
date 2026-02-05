import numpy as np
import sounddevice as sd

class SoundEngine:
    def __init__(self, samplerate=44100):
        self.samplerate = samplerate
        self.phase = 0.0

        self.freq = 440.0
        self.volume = 0.2

        self.stream = sd.OutputStream(
            samplerate=self.samplerate,
            channels=1,
            callback=self.callback
        )
        self.stream.start()

    def callback(self, outdata, frames, time, status):
        t = (np.arange(frames) + self.phase) / self.samplerate
        wave = np.sin(2 * np.pi * self.freq * t)

        outdata[:, 0] = self.volume * wave
        self.phase += frames

    def update(self, openness):
        self.freq = 200 + openness * 1000
        self.volume = 0.05 + openness * 0.3
