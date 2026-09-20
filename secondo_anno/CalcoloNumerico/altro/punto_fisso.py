import numpy as np
import matplotlib.pyplot as plt

f = lambda x: x-cos(x)
g = lambda x: np.cos(x)
x = np.linspace(-1,1,100)
y1 = f(x) # g(x)
y2 = x    # bisettrice
plt.figure()
plt.plot(x, y1)
plt.plot(x, y2, 'g')
plt.title('grafico di y=g(x) e y=x')
plt.show()

# condizioini di arresto
# condizioni su g. voglio trovare lo zero di f quindi sono meno immediate
# |x_k - g(x_k)| < t all'iterazione k, t = tolleranza
# condizioni su f. posso fermarmi quando sono vicino allo zero di f
# |f(x_k)< t|
def punto_fisso(g, f, x0, tol1, tol2, maxit) # maxit = nmax di iterazioni

  k = 0 # puntatore k
  while np.abs(f(x0))>tol1 & k < maxit #
    x_new = g(x0)
    cond = np.abs(x0-x_new)
    plt.plot([x0, x0], [x_new, x_new], 'b')
    if cond<tol2
      break
    plt.plot([x0, g(x0)], [x_new, g(x_new)], 'b')
    x0 = x_new
    k=k+1
    plt.show()
  return (x_new, k) # ritorna una tupla

x0 = 0
sol = punto_fisso(g, f, 0, 1.e-5, 1.e-6, 100) # 10^-5, 10^-6
print(f"soluzione punto fisso {sol(0)}")
print(f"numero di iterazioni {sol(1)}")
