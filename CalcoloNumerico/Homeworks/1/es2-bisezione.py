import numpy as np
from matplotlib import pyplot as plt
from numpy import cos


def f(x):
    return x**2 - cos(x)


def bisezione_con_tracciamento(f, a, b, tol, max_iter=50):
    c_history, f_history = [], []
    if f(a) * f(b) > 0:
        print(f"ATTENZIONE: Segno concorde in [{a}, {b}]")

    for i in range(max_iter):
        c = a + (b - a) / 2
        f_c = f(c)
        c_history.append(c)
        f_history.append(abs(f_c))

        if abs(f_c) < tol:
            break
        if f(a) * f_c < 0:
            b = c
        else:
            a = c
    return c, c_history, f_history


print("=" * 60)
print("ESERCIZIO 2: METODO DELLA BISEZIONE (Ex Punto Fisso)")
print("Funzione: f(x) = x^2 - cos(x)")
print("=" * 60)

root, c_hist, f_hist = bisezione_con_tracciamento(f, 0, 1.5, 1e-6)
print(f"Zero trovato in [{0}, {1.5}]: {root:.10f} in {len(c_hist)} iterazioni")
