class Pipeline:
    def __init__(self):
        self.steps = []

    def add_step(self, step):
        self.steps.append(step)

    def run(self, data):
        print("Running pipeline...")
        for step in self.steps:
            data = step.run(data)
        return data