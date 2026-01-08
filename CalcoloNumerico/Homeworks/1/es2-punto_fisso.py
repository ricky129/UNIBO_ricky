import os

os.environ['QT_QPA_PLATFORM_THEME'] = ''
os.environ['QT_STYLE_OVERRIDE'] = 'Fusion'

import numpy as np
from matplotlib import pyplot as plt
from numpy import cos, sqrt

def f(x):
    return x**2 - cos(x)

def g(x):
    return sqrt(cos(x))

def punto_fisso_track(g, x0, tol=1e-6, max_iter=100):

    x_history = [x0]
    f_abs_history = [abs(f(x0))]
    x_curr = x0

    for i in range(max_iter):
        try:
            x_next = g(x_curr)
        except ValueError:
            print(f"Errore matematico (es. radice negativa) a x={x_curr}")
            break

        x_history.append(x_next)
        residuo = abs(f(x_next))
        f_abs_history.append(residuo)

        x_curr = x_next
        if residuo < tol:
            break

    return x_curr, x_history, f_abs_history

print("=" * 60)
print("ESERCIZIO 2: METODO DEL PUNTO FISSO")
print("Funzione: f(x) = x^2 - cos(x)")
print("Funzione di iterazione: g(x) = sqrt(cos(x))")
print("=" * 60)

initial_points = [0.1, 0.5, 0.9, 1.0]
results = []
tolerance = 1e-8
max_it = 50

for x0 in initial_points:
    print(f"\nTest x0 = {x0}")
    root, x_hist, f_hist = punto_fisso_track(g, x0, tol=tolerance, max_iter=max_it)

    print(f"  -> Iterazioni: {len(f_hist)-1}")
    print(f"  -> Punto fisso: {root:.10f}")
    print(f"  -> |f(x)| finale: {f_hist[-1]:.2e}")

    results.append({
        'x0': x0,
        'x_hist': x_hist,
        'f_hist': f_hist,
        'root': root
    })

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

x_vals = np.linspace(0, 1.1, 400)
ax1.plot(x_vals, x_vals, 'g--', label='y=x', alpha=0.5)
ax1.plot(x_vals, g(x_vals), 'r-', label='g(x)=sqrt(cos(x))')

colors = plt.cm.viridis(np.linspace(0, 1, len(results)))

for i, res in enumerate(results):
    x_hist = res['x_hist']
    steps = min(10, len(x_hist))

    cob_x = []
    cob_y = []
    for j in range(steps - 1):
        cob_x.extend([x_hist[j], x_hist[j], x_hist[j+1]])
        cob_y.extend([x_hist[j], x_hist[j+1], x_hist[j+1]])

    ax1.plot(cob_x, cob_y, color=colors[i], alpha=0.6, linewidth=1,
             label=f"Cobweb x0={res['x0']}")

ax1.set_title("Iterazioni di Punto Fisso (Cobweb plot)")
ax1.set_xlabel("x")
ax1.set_ylabel("g(x)")
ax1.legend()
ax1.grid(True, alpha=0.3)

for i, res in enumerate(results):
    ax2.semilogy(range(len(res['f_hist'])), res['f_hist'],
                 marker='o', markersize=3, color=colors[i],
                 label=f"x0={res['x0']}")

ax2.set_title("Convergenza |f(x_k)|")
ax2.set_xlabel("Iterazione k")
ax2.set_ylabel("|f(x_k)| (scala log)")
ax2.grid(True, which='both', alpha=0.3)
ax2.legend()

plt.tight_layout()