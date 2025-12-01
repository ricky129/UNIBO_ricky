import matplotlib.pyplot as plt
import numpy as np


def plot_mathematical_function(
  func,
  a,
  b,
  N = 50,
  title="Graph of f(x)",
  xlabel="x",
  ylabel="f(x)",
  show_grid=True,
  show_plot=True
):
  x = np.linspace(a, b, N)
  y = func(x)

  plt.figure()
  # Get the current Axes object
  ax = plt.gca()
  plt.plot(x, y)
  plt.title(title)
  plt.xlabel(xlabel)
  plt.ylabel(ylabel)

  ax.spines['bottom'].set_color('red')
    # Set the color for the y-axis spine ("left") to blue
  ax.spines['left'].set_color('blue')

  if show_grid:
    plt.grid()

  if show_plot:
    plt.show()
