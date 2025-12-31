import os

os.environ['QT_QPA_PLATFORM_THEME'] = ''
os.environ['QT_STYLE_OVERRIDE'] = 'Fusion'

import numpy as np
from matplotlib import pyplot as plt
from numpy import exp


def newton(f, Df, x0, errorTol, errorTol2, maxIter=20):
    x = x0
    errorestimate = 1
    functionestimate = 1
    k = 0
    while (errorestimate >= errorTol or functionestimate >= errorTol2 and k < maxIter):
        fx = f(x)
        Dfx = Df(x)
        x -= fx / Dfx
        errorestimate = abs(fx / Dfx)
        functionestimate = abs(fx)
        k = k + 1
    return (x, errorestimate, functionestimate, k)


def f(x):
    return exp(x) - 3*x


def Df(x):
    return exp(x) - 3


# ============ PARAMETRI CONFIGURABILI ============
# MODIFICA QUESTI VALORI PER ANALIZZARE DIVERSI COMPORTAMENTI
x0 = 1.0  # Punto iniziale (prova: 0.5, 1.0, 2.0, 3.0)
errorTol = 1e-6  # Tolleranza su |f(x_k) / f'(x_k)| (errore stimato)
errorTol2 = 1e-7  # Tolleranza su |f(x_k)| (residuo)
maxIter = 50  # Numero massimo di iterazioni

print("=" * 60)
print("METODO DI NEWTON")
print("=" * 60)
print(f"Funzione: f(x) = exp(x) - 3x")
print(f"Derivata: f'(x) = exp(x) - 3")
print(f"Punto iniziale x0: {x0}")
print(f"Tolleranza |f(x_k)/f'(x_k)|: {errorTol}")
print(f"Tolleranza |f(x_k)|: {errorTol2}")
print(f"Numero massimo di iterazioni: {maxIter}")
print("=" * 60)

# Calcola la convergenza |f(x_k)| per iterazione
f_abs_values = []
x_temp = x0

print(f"Iterazione 0: x_0 = {x_temp:.10f}, f(x_0) = {f(x_temp):.10f}")

for k in range(maxIter):
    fx = f(x_temp)
    Dfx = Df(x_temp)
    if Dfx == 0:
        print(f"Errore: Derivata nulla a x = {x_temp}")
        break
    x_temp -= fx / Dfx
    f_abs_values.append(abs(f(x_temp)))

    print(f"Iterazione {k+1}: x_{k+1} = {x_temp:.10f}, f(x_{k+1}) = {f(x_temp):.10e}, |f(x_{k+1})| = {abs(f(x_temp)):.2e}")

    # Criterio di arresto
    errorestimate = abs(fx / Dfx)
    functionestimate = abs(f(x_temp))
    if errorestimate < errorTol and functionestimate < errorTol2:
        break

(zero, error, functionvalue, iterations) = newton(f, Df, x0, errorTol, errorTol2, maxIter)

print("=" * 60)
print(f"Soluzione: x* ≈ {zero:.10f}")
print(f"Errore stimato |f(x*)/f'(x*)|: {error:.2e}")
print(f"Residuo |f(x*)|: {functionvalue:.2e}")
print(f"Iterazioni: {iterations}")
print("=" * 60)

# ============ PLOTTING ============
# Crea figura con due subplot side by side
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

# Primo subplot: Grafico della funzione
a_plot = 0.0
b_plot = 1.5
x_plot = np.linspace(a_plot, b_plot, 100)
y_plot = f(x_plot)
ax1.plot(x_plot, y_plot, 'b-', linewidth=2, label='f(x)')
ax1.axhline(y=0, color='k', linestyle='-', linewidth=0.5)
ax1.plot(zero, f(zero), 'ro', markersize=10, label=f'Zero: x ≈ {zero:.6f}')
ax1.plot(x0, f(x0), 'g^', markersize=10, label=f'Punto iniziale: x0 = {x0}')
ax1.set_title('f(x) = exp(x) - 3x - Metodo di Newton')
ax1.set_xlabel('x')
ax1.set_ylabel('f(x)')
ax1.legend()
ax1.grid(True, alpha=0.3)

# Secondo subplot: Convergenza |f(x_k)| per iterazione
if len(f_abs_values) > 0:
    ax2.plot(range(1, len(f_abs_values) + 1), f_abs_values, 'c-', linewidth=2, marker='o', markersize=6)
    ax2.set_title("|f(x_k)| per iterazione - Metodo di Newton")
    ax2.set_xlabel("Iterazione k")
    ax2.set_ylabel("|f(x_k)|")
    ax2.set_yscale('log')
    ax2.grid(True, which='both', alpha=0.3)

plt.tight_layout()
plt.show()
