import os

os.environ['QT_QPA_PLATFORM_THEME'] = ''
os.environ['QT_STYLE_OVERRIDE'] = 'Fusion'

import matplotlib.pyplot as plt
import numpy as np
from numpy import cos


def f(x):
    return x - cos(x)

def bisezione(f, a, b, N):
    c = a + (b - a) / 2
    for i in range(N):
        c = a + (b - a) / 2
        if f(a) * f(c) < 0:
            b = c
        else:
            a = c
    return c


# ============ PARAMETRI CONFIGURABILI ============
# Intervallo iniziale per la bisezione
a = -1  # Estremo sinistro
b = 1   # Estremo destro

# Numero di iterazioni
N = 10

print("=" * 60)
print("METODO DELLA BISEZIONE")
print("=" * 60)
print(f"Funzione: f(x) = x - cos(x)")
print(f"Intervallo iniziale: [{a}, {b}]")
print(f"Numero di iterazioni: {N}")
print("=" * 60)

# Traccia tutti i valori di c ad ogni iterazione per plotting
c_values = []
f_abs_values = []
a_temp = a
b_temp = b

print(f"Iterazione 0: a = {a_temp:.10f}, b = {b_temp:.10f}")

for i in range(N):
    c = a_temp + (b_temp - a_temp) / 2
    c_values.append(c)
    f_abs_values.append(abs(f(c)))

    print(f"Iterazione {i+1}: c = {c:.10f}, f(c) = {f(c):.10e}, |f(c)| = {abs(f(c)):.2e}")

    if f(a_temp) * f(c) < 0:
        b_temp = c
    else:
        a_temp = c

c_final = bisezione(f, a, b, N)

print("=" * 60)
print(f"Zero approssimato: {c_final:.10f}")
print(f"Valore f(zero): {f(c_final):.10e}")
print(f"|f(zero)|: {abs(f(c_final)):.2e}")
print("=" * 60)

# ============ PLOTTING ============
# Crea figura con due subplot side by side
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

# Primo subplot: Grafico della funzione
x_plot = np.linspace(a, b, 200)
y_plot = f(x_plot)
ax1.plot(x_plot, y_plot, 'b-', linewidth=2, label='f(x) = x - cos(x)')
ax1.axhline(y=0, color='k', linestyle='-', linewidth=0.5)
ax1.plot(c_final, f(c_final), 'ro', markersize=10, label=f'Approssimazione: x ≈ {c_final:.6f}')
ax1.set_title('f(x) = x - cos(x) - Metodo della Bisezione')
ax1.set_xlabel('x')
ax1.set_ylabel('f(x)')
ax1.legend()
ax1.grid(True, alpha=0.3)

# Secondo subplot: Convergenza |f(c_k)| per iterazione
if len(f_abs_values) > 0:
    ax2.plot(range(len(f_abs_values)), f_abs_values, 'b-', linewidth=2, marker='o', markersize=6)
    ax2.set_title("|f(c_k)| per iterazione - Metodo della Bisezione")
    ax2.set_xlabel("Iterazione k")
    ax2.set_ylabel("|f(c_k)|")
    ax2.set_yscale('log')
    ax2.grid(True, which='both', alpha=0.3)

plt.tight_layout()
plt.show()
