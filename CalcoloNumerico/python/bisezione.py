import numpy as np
import matplotlib.pyplot as plt

a = -1
b = 1
x = np.linspace(a,b,1) # senza mettere niente, il numero di punti di default è 50
y = x - np.cos(x) # funzione di cui vogliamo trovare lo zero
plt.figure()
plt.plot(x,y)
y1 = np.zeros(len(x))
plt.plot(x, y1, 'r')
plt.show()

N = 15
f = lambda x: x-np.cos(x)

def bisezione(fun, a, b, N)
  for i in range(N):
    c=(a+b)/2
    if fun(a)*fun(c)>0
      a = c # sostituisco al posto del primo estremo, il punto medio (intervallo di sinistra)
    else
      b = c # intervallo di destra
  return c

sol = bisezione(f, a, b, N)
print(f"soluzione bisezione {sol}")

# da finire appunti