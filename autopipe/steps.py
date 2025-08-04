import time
import random

class PipelineStep:
    def __init__(self, name):
        self.name = name

    def run(self, data):
        raise NotImplementedError("Each step must implement 'run' method")

class AddNoiseStep(PipelineStep):
    def run(self, data):
        print(f"[{self.name}] Adding noise...")
        return [x + random.uniform(-0.1, 0.1) for x in data]

class NormalizeStep(PipelineStep):
    def run(self, data):
        print(f"[{self.name}] Normalizing...")
        max_val = max(abs(x) for x in data)
        return [x / max_val if max_val != 0 else x for x in data]

class SmoothStep(PipelineStep):
    def run(self, data):
        print(f"[{self.name}] Smoothing...")
        smoothed = []
        for i in range(len(data)):
            neighborhood = data[max(0, i-1):i+2]
            smoothed.append(sum(neighborhood) / len(neighborhood))
        return smoothed