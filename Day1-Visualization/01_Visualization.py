# Day 1 – Loss Function Visualization

import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-5, 5, 100)
loss = x**2

plt.plot(x, loss)
plt.xlabel("Model Parameter")
plt.ylabel("Loss")
plt.title("Loss Function Curve")
plt.show()
