from autopipe.steps import AddNoiseStep, NormalizeStep, SmoothStep
from autopipe.engine import Pipeline
import matplotlib.pyplot as plt

data = [i for i in range(100)]

pipe = Pipeline()
pipe.add_step(AddNoiseStep("Noise"))
pipe.add_step(NormalizeStep("Normalize"))
pipe.add_step(SmoothStep("Smooth"))

result = pipe.run(data)

plt.plot(data, label="Original")
plt.plot(result, label="Processed")
plt.legend()
plt.title("AutoPipelineX Example")
plt.show()