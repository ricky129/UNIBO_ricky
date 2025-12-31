import matplotlib.pyplot as plt
import numpy as np

rho = 0.5  # fattore di riduzione del passo nel backtracking

# riduce il passo se è troppo grande per raggiungere il minimo f(x_k - alpha * grad(f(x_k))) < f(x_k) + beta * alpha * grad(f(x_k))^2
def backtracking (f, df, x):
  alpha = 1
  while f(x-alpha*df(x)) > f(x) + 0.25*alpha*np.linalg.norm(df(x)):
    alpha = rho*alpha
  return alpha

def GD(f, df, x0, alpha, maxit, x_true):
  k = 0
  x = x0  # initialize x to avoid possibly unbound variable
  errore = np.zeros((maxit,)) # crea un numpy array di dimensioni date dalla tupla, in questo caso un vettore colonna
  fun = np.zeros((maxit,))
  grad = np.zeros((maxit,))
  errore[k] = np.abs(x_true-x0) # norma dell'errore
  fun[k] = f(x0) # inizializzato il primo valore di fun con l'iterato corrente
  grad[k] = np.abs(df(x0))

  while k<maxit-1:
    alpha = backtracking(f, df, x0)
    x = x0 - alpha * df(x0) # iterazione
    k=k+1
    x0=x
    errore[k] = np.abs(x_true-x0)
    fun[k] = f(x0)
    grad[k] = np.abs(df(x0))

  return x, k, errore, fun, grad

f = lambda x: (x-1)**2+np.exp(x)
df = lambda x: 2*(x-1)+np.exp(x) # derivata calcolata analiticamente invece che approssimata con un metodo
alpha = 1.e-2 # passo
x0 = 0
x_true=0.31492  # soluzione esatta per calcolare l'imprecisione
maxit = 400

sol, numit, errore, fun, grad = GD(f, df, x0, alpha, maxit, x_true) # sol = x, numit = k
print(f"soluzione calcolata {sol} in {numit} iterazioni")
print(f"errore {np.abs(x_true-sol)}")
"""
plt.plot(errore)
plt.show()
plt.figure()

l'errore aumenta velocemente all'inzio e si schiaccia verso lo zero, più aumentano le iterazioni, ma dopo un po' cambia
di pochissimo. In generale i grafici degli errori hanno sempre un andamento di questo tipo. Per questo mettiamo i criteri di
arresto, perché dopo un tot di iterazioni l'errore cambia poco.

Quando il valore del gradiente non decresce più ed è ancora abbastanza grande, vuol dire che sono in una valle della mia
funzione che non è un minimo. Se è sufficientemente piccolo vuol dire che ho raggiunto un minimo.

Quando ho uno degli assi con una scala molto alta, devo creare il grafico in scala logaritmica: plt.semilogy().
"""
