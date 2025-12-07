import numpy as np
from matplotlib import pyplot as plt
from numpy import cos, sqrt


def f_1(x): return x**2 - cos(x)
def g_1(x): return sqrt(cos(x))
"""
Dominio della funzione iniziale f(x) = [0, 1]
g'(x) = -sin(x)/(2*sqrt(cos(x)))
|g'(x)|<1 per x in [0, 1]
"""

g=g_1
a=0.01
b=1
x=np.linspace(a,b)
iterations=1000

# Inizia da sinistra

x_k=a
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))

ax1.set_title("iterazioni di punto fisso")
ax1.plot(x,x,'g', label='y=x')
ax1.plot(x,g(x),'r', label='g(x)')
ax1.plot(x, f_1(x), 'm', label='f(x)') # Plot f(x)
ax1.legend()

f_abs_values = [] # Initialize list to store |f(x_k)|

for k in range(iterations):
     g_x_k=g(x_k)
     ax1.plot([x_k,x_k], [x_k,g(x_k)],'b')
     x_k_plus_1=g(x_k)
     # collega il nuovo x_k sulla retta y=x
     ax1.plot([x_k,g(x_k)],[x_k_plus_1,x_k_plus_1],'b')
     x_k=x_k_plus_1
     f_abs_values.append(abs(f_1(x_k))) # Store |f(x_k)|
     print(f"x_{k+1}={x_k_plus_1}")

ax2.set_title("|f(x_k)| per iterazione")
ax2.plot(range(iterations), f_abs_values, 'c-')
ax2.set_xlabel("Iterazione")
ax2.set_ylabel("|f(x_k)|")
ax2.set_yscale('log') # Use log scale for better visualization of convergence

plt.tight_layout() # Adjust layout to prevent overlap
plt.show()
