from somerandomstuff.plot import Plot
import numpy as np

x = np.linspace(0, 6.28, 6281)
y = np.sin(x)
some_plot = Plot(x, y)

some_plot.plot()