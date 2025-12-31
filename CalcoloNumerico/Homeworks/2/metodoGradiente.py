import matplotlib.pyplot as plt
import numpy as np

rho = 0.5  # fattore di riduzione del passo nel backtracking

# ============================================================================
# BACKTRACKING: Come scegliere la lunghezza del passo alpha_k
# ============================================================================
# Ricerca in linea inesatta: trova alpha_k che soddisfa la condizione di Armijo
#
# Condizione di Armijo (univariata): f(x - alpha*df(x)) <= f(x) + beta*alpha*|df(x)|^2
# Condizione di Armijo (multivariata): f(x - alpha*grad) <= f(x) + c*alpha*||grad||^2
#
# In multivariato:
# - |df(x)| → ||∇f(x)|| (norma del vettore gradiente)
# - |df(x)|^2 → ||∇f(x)||^2 (norma al quadrato)
def backtracking(f, df, x):
  alpha = 1 # passo iniziale
  grad = df(x) # calcola il gradiente nel punto x
  grad_norm_sq = np.linalg.norm(grad)**2 # ||∇f(x)||^2
  f_x = f(x) # f(x) valore attuale della funzione
  # riduci finché Armijo non è soddisfatta
  while f(x + alpha * grad) > f(x) + 0.25 * alpha * grad_norm_sq:
      alpha = rho * alpha
  return alpha


# ============================================================================
# GRADIENT DESCENT PER FUNZIONI MULTIVARIABILI
# ============================================================================
#
# SCHEMA GENERALE UNIVARIATO (quello che hai fatto a lezione):
# ───────────────────────────────────────────────────────────
# x_0 = punto iniziale (uno scalare)
# for k = 0, 1, 2, ...:
#     alpha_k = backtracking(f, df, x_k)          # trova il passo
#     x_{k+1} = x_k - alpha_k * df(x_k)           # aggiornamento
#     if |df(x_k)| < tolleranza: break
#
# TRASFORMAZIONE A MULTIVARIATO:
# ──────────────────────────────
# x_0 = vettore iniziale [x1_0, x2_0, ..., xn_0]
# for k = 0, 1, 2, ...:
#     alpha_k = backtracking(f, df, x_k)          # trova il passo (UGUALE!)
#     x_{k+1} = x_k - alpha_k * ∇f(x_k)           # aggiornamento (ora con vettori)
#     if ||∇f(x_k)|| < tolleranza: break          # noma del vettore gradiente
#
# La STRUTTURA rimane identica, cambia solo che adesso:
# - x_k è un vettore (array numpy)
# - df(x_k) = ∇f(x_k) è il vettore gradiente (array numpy)
# - |df(x_k)| → ||∇f(x_k)|| (norma euclidea)
# - L'operazione x_k - alpha_k * ∇f(x_k) è tra vettori
#
def GD(f, df, x0, alpha, maxit, x_true):
    k = 0
    x = np.array(x0, dtype=float)  # initialize x as a vector
    errore = np.zeros(
        (maxit,)
    )  # crea un numpy array di dimensioni date dalla tupla, in questo caso un vettore colonna
    fun = np.zeros((maxit,))
    grad = np.zeros((maxit,))
    errore[k] = np.abs(x_true - x0)  # norma dell'errore
    fun[k] = f(x0)  # inizializzato il primo valore di fun con l'iterato corrente
    grad[k] = np.abs(df(x0))

    while k < maxit - 1:
        alpha = backtracking(f, df, x0)
        x = x0 - alpha * df(x0)  # iterazione
        k = k + 1
        x0 = x
        errore[k] = np.abs(x_true - x0)
        fun[k] = f(x0)
        grad[k] = np.abs(df(x0))

    return x, k, errore, fun, grad


f = lambda x: (x - 1) ** 2 + np.exp(x)
df = lambda x: 2 * (x - 1) + np.exp(
    x
)  # derivata calcolata analiticamente invece che approssimata con un metodo
alpha = 1.0e-2  # passo
x0 = 0
x_true = 0.31492  # soluzione esatta per calcolare l'imprecisione
maxit = 400

sol, numit, errore, fun, grad = GD(
    f, df, x0, alpha, maxit, x_true
)  # sol = x, numit = k
print(f"soluzione calcolata {sol} in {numit} iterazioni")
print(f"errore {np.abs(x_true - sol)}")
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
