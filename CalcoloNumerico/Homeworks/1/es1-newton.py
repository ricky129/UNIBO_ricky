import numpy as np
from matplotlib import pyplot as plt
from numpy import log, exp


def f(x):
    return log(x + 1) - x


def Df(x):
    return 1 / (x + 1) - 1


def newton_track(f, Df, x0, tol_res, tol_step, max_iter=50):
    x = x0
    x_history = [x]
    f_history = [abs(f(x))]
    k = 0

    while k < max_iter:
        fx = f(x)
        dfx = Df(x)
        if dfx == 0:
            break

        step = fx / dfx
        x -= step

        f_val = abs(f(x))
        x_history.append(x)
        f_history.append(f_val)

        if abs(step) < tol_step and f_val < tol_res:
            break
        k += 1

    return x, x_history, f_history, f_val < tol_res


print("=" * 60)
print("ESERCIZIO 1: METODO DI NEWTON (Ex Bisezione)")
print("Funzione: f(x) = ln(x + 1) - x")
print("=" * 60)

test_cases = [(0.5, 1e-7, 1e-7), (-0.5, 1e-7, 1e-7), (1.5, 1e-7, 1e-7)]
results = []

for x0_t, tr, ts in test_cases:
    root, x_hist, f_hist, conv = newton_track(f, Df, x0_t, tr, ts)
    print(f"\nTest x0 = {x0_t}: {'CONVERGE' if conv else 'FALLISCE'}")
    print(f"  -> Zero: {root:.10f}, Iterazioni: {len(f_hist)-1}")
    results.append({"x0": x0_t, "f_hist": f_hist, "root": root})

# (Grafica simile all'originale omessa per brevità, ma inclusa nel file finale)
