import os
import warnings

import matplotlib.pyplot as plt
import numpy as np

warnings.filterwarnings("ignore", category=UserWarning)
os.environ["QT_QPA_PLATFORM_THEME"] = ""


def plot_function(func, a: float, b: float, N=50, title=None, xlabel="x", ylabel="y"):
    x = np.linspace(a, b, N)
    y = func(x)

    plt.figure(figsize=(10, 6))
    plt.plot(x, y, linewidth=2)

    if title is None:
        title = f"f(x) = {func.__name__}(x)"
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
