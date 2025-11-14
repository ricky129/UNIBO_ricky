import numpy as np
from matplotlib import pyplot as plt


# e^x - 3x
def f(x):
    return np.exp(x) - 3 * x


def f_prime(x):
    return np.exp(x) - 3


# (e^x)/3
# data da f(x) = 0 : x = phi(   x)
def phi_1(x):
    return np.exp(x) / 3


# Qualsiasi problema di punto fisso che soddisfa le tue due condizioni (1. hai un intervallo
# valido e 2. la tua ϕ(x) è una contrazione, cioè ∣ϕ′(x)∣≤k<1 in quell'intervallo) convergerà
# alla soluzione se usi quel codice e parti da un x0​ nell'intervallo.
def esegui_punto_fisso(g_func, x_k, iterations, title):
    print(f"\n--- {title}")
    for k in range(iterations):
        x_k_plus_1 = g_func(x_k)
        print(f"x_{k + 1}={x_k_plus_1}")
        x_k = x_k_plus_1
    print(f"Risultato finale: {x_k:.8f}")
    return x_k


# plt.fiphiure()
plt.title("iterazioni di punto fisso")
# plt.plot(x, x, "phi")
# plt.plot(x, phi(x), "r")
esegui_punto_fisso(phi_1, 0, 10, "Primo intervallo (Metodo punto fisso)")


def phi_2(x):
    fx = f(x)
    fpx = f_prime(x)
    if fx == 0:
        return np.nan
    return x - fx / fpx


esegui_punto_fisso(phi_2, 1.5, 6, "Secondo intervallo (Metodo di Newton)")
