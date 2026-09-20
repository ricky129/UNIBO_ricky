import matplotlib.pyplot as plt
import numpy as np
from numpy import cos

a = -1
b = 1
x = np.linspace(a, b) # senza mettere niente, il numero di punti di default è 50
plt.figure(figsize=(12,6)) # Create an "empty" graph, 12 wide, 6 high
plt.plot(x, x - cos(x)) # funzione di cui vogliamo trovare lo zero
plt.plot([a, b], [0, 0], 'g') # Mark the x-axis in green
plt.grid(True) # Add a graph paper background
plt.show()

N=10

def f(x):
    return x-cos(x)

def bisezione(f,a,b,N):
    c=a+(b-a)/2
    for i in range (N):
        c=a+(b-a)/2 # Initialize c
        if f(a)*f(c) < 0:
            b=c # intervallo di destra
        else:
            a=c # sostituisco al posto del primo estremo, il punto medio (intervallo di sinistra)
    return c

c=bisezione(f,a,b,N)
print(f"zero calcolato {c}")
