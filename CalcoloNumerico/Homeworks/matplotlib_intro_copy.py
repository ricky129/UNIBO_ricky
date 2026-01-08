import os
import warnings

import matplotlib.pyplot as plt
import numpy as np

# Suppress Qt style warnings
warnings.filterwarnings('ignore', category=UserWarning)
os.environ['QT_QPA_PLATFORM_THEME'] = ''

"""
Plot any mathematical function.

Parameters:
- func: the function to plot (e.g., np.sin, np.cos, or a custom function)
- a: start of x range
- b: end of x range
- N: number of points
- title: plot title (defaults to function name)
- xlabel: label for x-axis
- ylabel: label for y-axis
"""
def plot_function(func, a: float, b: float, N=50, title=None, xlabel='x', ylabel='y'):
    x = np.linspace(a, b, N)
    y = func(x)  # apply the function to all x values

    plt.figure(figsize=(10, 6))
    plt.plot(x, y, linewidth=2)

    # Use function name if no title provided
    if title is None:
        title = f'f(x) = {func.__name__}(x)'
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    # plt.show()
