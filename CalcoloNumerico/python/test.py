import numpy as np
import matplotlib.pyplot as plt

a = 0
b = 2 * np.pi
N = 50

x = np.linspace(a, b, N)  # vettore equispaziato tra a e b compresi
y = np.sin(x)  # stesso numero di elementi di x e come elementi sin(x)

plt.pyplot(a, b)  # apre una finestra grafica
plt.show()  # chiude la finestra grafica
