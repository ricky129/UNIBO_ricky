import os

os.environ['QT_QPA_PLATFORM_THEME'] = ''
os.environ['QT_STYLE_OVERRIDE'] = 'Fusion'

import numpy as np
from matplotlib import pyplot as plt
from numpy import cos, sqrt


# ============ EXERCISE FUNCTIONS ============
def f_1(x):
    return x**2 - cos(x)


def g_1(x):
    return sqrt(cos(x))


g = g_1
a = 0.01
b = 1
x = np.linspace(a, b)

# ============ PARAMETRI CONFIGURABILI ============
# Punto iniziale per il metodo del punto fisso
x_init = 0.01  # Prova: 0.01, 0.5, 0.8, 0.99


# Tolleranza per il criterio di arresto |f(x_k)|
tolerance = 1e-6

# Numero massimo di iterazioni
max_iterations = 1000

print("=" * 60)
print("METODO DEL PUNTO FISSO - Analisi della Convergenza")
print("=" * 60)
print(f"Funzione: f(x) = x² - cos(x)")
print(f"Funzione di iterazione: g(x) = sqrt(cos(x))")
print(f"Punto iniziale x0: {x_init}")
print(f"Tolleranza |f(x_k)|: {tolerance}")
print(f"Numero massimo di iterazioni: {max_iterations}")
print("=" * 60)

# ============ TRACKING FOR PLOTTING (separate from original algorithm) ============
# Calcola la convergenza |f(x_k)| per iterazione
f_abs_values = []
x_temp = x_init

f_x_k = f_1(x_temp)
print(f"Iter 0: x_0 = {x_temp:.10f}, f(x_0) = {f_x_k:.2e}, |f(x_0)| = {abs(f_x_k):.2e}")

for k in range(max_iterations):
    g_x_k = g(x_temp)
    x_temp = g_x_k
    f_x_k = f_1(x_temp)
    f_abs_values.append(abs(f_x_k))

    print(f"Iter {k+1}: x_{k+1} = {x_temp:.10f}, f(x_{k+1}) = {f_x_k:.2e}, |f(x_{k+1})| = {abs(f_x_k):.2e}")

    # Criterio di arresto: |f(x_k)| < tolleranza
    if abs(f_x_k) < tolerance:
        print(f"\n✓ Convergenza raggiunta all'iterazione {k+1}")
        print(f"Punto fisso trovato: x ≈ {x_temp:.10f}")
        print(f"|f(x)| = {abs(f_x_k):.2e}")
        print("=" * 60)
        break
else:
    print(f"\n✗ Massimo numero di iterazioni ({max_iterations}) raggiunto")
    print(f"Ultimo punto: x ≈ {x_temp:.10f}")
    print(f"|f(x)| = {abs(f_x_k):.2e}")
    print("=" * 60)

# ============ PLOTTING ============
# Crea figura con due subplot side by side
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))

# Primo subplot: Iterazioni di Punto Fisso
ax1.set_title("Iterazioni di Punto Fisso")
ax1.plot(x, x, 'g', label='y=x')
ax1.plot(x, g(x), 'r', label='g(x)')
ax1.plot(x, f_1(x), 'm', label='f(x)')

# Traccia le iterazioni sul grafico
x_k_plot = x_init
for k in range(min(10, len(f_abs_values))):
    g_x_k = g(x_k_plot)
    ax1.plot([x_k_plot, x_k_plot], [x_k_plot, g(x_k_plot)], 'b', alpha=0.3)
    x_k_plus_1 = g(x_k_plot)
    ax1.plot([x_k_plot, g(x_k_plot)], [x_k_plus_1, x_k_plus_1], 'b', alpha=0.3)
    x_k_plot = x_k_plus_1

ax1.legend()
ax1.grid(True, alpha=0.3)

# Secondo subplot: Convergenza |f(x_k)| per iterazione
ax2.set_title("|f(x_k)| per iterazione")
ax2.plot(range(len(f_abs_values)), f_abs_values, 'c-', linewidth=2, marker='o', markersize=6)
ax2.set_xlabel("Iterazione k")
ax2.set_ylabel("|f(x_k)|")
ax2.set_yscale('log')
ax2.grid(True, which='both', alpha=0.3)

plt.tight_layout()
plt.show()

x_solution = 0.8241323123025224
result = x_solution**2 - np.cos(x_solution)
print(f"Soluzione analitica: x = {x_solution}")
print(f"f({x_solution}) = {result}")
