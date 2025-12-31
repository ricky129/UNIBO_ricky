import os

os.environ['QT_QPA_PLATFORM_THEME'] = ''
os.environ['QT_STYLE_OVERRIDE'] = 'Fusion'

import numpy as np
from matplotlib import pyplot as plt
from numpy import sin


def f_1(x):
    return sin(x) - x / 2


def g_1(x):
    return 2 * sin(x)


"""
Dominio della funzione iniziale f(x) = [0, pi]
g'(x) = 2*cos(x)
|g'(x)|<1 per x in [0, pi]
"""

g = g_1
a = 0.01
b = 3.14
x = np.linspace(a, b)

# ============ PARAMETRI CONFIGURABILI ============
# Punto iniziale per il metodo del punto fisso
x_0 = 0.01  # Prova: 0.01, 1.0, 2.0, 3.0

# Tolleranza per il criterio di arresto: |f(x_k)| < tolerance
tolerance = 1e-6

# Numero massimo di iterazioni
iterations = 1000

print("=" * 60)
print("METODO DEL PUNTO FISSO - Analisi della Convergenza")
print("=" * 60)
print(f"Funzione: f(x) = sin(x) - x/2")
print(f"Funzione di iterazione: g(x) = 2*sin(x)")
print(f"Punto iniziale x0: {x_0}")
print(f"Tolleranza |f(x_k)|: {tolerance}")
print(f"Numero massimo di iterazioni: {iterations}")
print("=" * 60)

# Inizia dal punto iniziale
x_k = x_0
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))

ax1.set_title("Iterazioni di Punto Fisso")
ax1.plot(x, x, 'g', label='y=x')
ax1.plot(x, g(x), 'r', label='g(x)')
ax1.plot(x, f_1(x), 'm', label='f(x)')
ax1.legend()

f_abs_values = []  # Store |f(x_k)|
converged = False
iteration_count = 0

f_x_k = f_1(x_k)
print(f"Iter 0: x_0 = {x_k:.10f}, f(x_0) = {f_x_k:.2e}, |f(x_0)| = {abs(f_x_k):.2e}")

for k in range(iterations):
    g_x_k = g(x_k)
    ax1.plot([x_k, x_k], [x_k, g(x_k)], 'b', alpha=0.3)
    x_k_plus_1 = g(x_k)
    # collega il nuovo x_k sulla retta y=x
    ax1.plot([x_k, g(x_k)], [x_k_plus_1, x_k_plus_1], 'b', alpha=0.3)
    x_k = x_k_plus_1
    f_x_k = f_1(x_k)
    f_abs_values.append(abs(f_x_k))  # Store |f(x_k)|
    iteration_count = k + 1

    print(f"Iter {k+1}: x_{k+1} = {x_k:.10f}, f(x_{k+1}) = {f_x_k:.2e}, |f(x_{k+1})| = {abs(f_x_k):.2e}")

    # Criterio di arresto: |f(x_k)| < tolleranza
    if abs(f_x_k) < tolerance:
        converged = True
        print(f"\n✓ Convergenza raggiunta all'iterazione {iteration_count}")
        print(f"Punto fisso trovato: x ≈ {x_k:.10f}")
        print(f"|f(x)| = {abs(f_x_k):.2e}")
        print("=" * 60)
        break
else:
    print(f"\n✗ Massimo numero di iterazioni ({iterations}) raggiunto")
    print(f"Ultimo punto: x ≈ {x_k:.10f}")
    print(f"|f(x)| = {abs(f_x_k):.2e}")
    print("=" * 60)

ax2.set_title("|f(x_k)| per iterazione")
ax2.plot(range(len(f_abs_values)), f_abs_values, 'c-', linewidth=2, marker='o', markersize=6)
ax2.set_xlabel("Iterazione k")
ax2.set_ylabel("|f(x_k)|")
ax2.set_yscale('log')
ax2.grid(True, which='both', alpha=0.3)

plt.tight_layout()
plt.show()
