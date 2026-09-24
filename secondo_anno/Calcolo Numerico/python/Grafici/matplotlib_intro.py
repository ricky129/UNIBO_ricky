import matplotlib.pyplot as plt
import numpy as np

a = 0
b = 2 * np.pi
N = 50

x = np.linspace(a, b, N)  # vettore equispaziato tra a e b compresi
y = np.sin(x)  # stesso numero di elementi di x e come elementi sin(x)


# Visualizzazione
plt.plot(x, y)
plt.title('Un grafico di f(x) = sin(x)')
plt.xlabel('x')
plt.ylabel('y = sin(x)')
plt.grid()
plt.show()

# Rappresentiamo meno punti
N = 8
x = np.linspace(a, b, N)
y = np.sin(x)

# Visualizzazione
plt.plot(x, y)
plt.show()
