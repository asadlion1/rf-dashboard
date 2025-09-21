import random, math
from .base import Driver

class MockRF(Driver):
    def __init__(self, f0=2.45e9):
        self.f0 = f0
        self.f = f0

    def connect(self): return True

    def set_frequency(self, hz): self.f = hz

    def measure(self):
        detune = abs(self.f - self.f0)/self.f0
        gain = 15 - 40*(detune**2) + random.gauss(0, 0.25)
        rl = -18 + 10*detune + random.gauss(0, 0.5)
        return {"gain_db": gain, "return_loss_db": rl}
