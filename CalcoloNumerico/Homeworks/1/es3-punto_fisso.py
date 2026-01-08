import os

os.environ['QT_QPA_PLATFORM_THEME'] = ''
os.environ['QT_STYLE_OVERRIDE'] = 'Fusion'

import numpy as np
from matplotlib import pyplot as plt
from numpy import sin

def f(x):
    return sin(x) - x / 2

def g(x):
    return 2 * sin(x)

def punto_fisso_track(g, x0, tol=1e-6, max_iter=100):

    x_history = [x0]
    f_abs_history = [abs(f(x0))]
    x_curr = x0

    converged = False
    for i in range(max_iter):
        x_next = g(x_curr)

        x_history.append(x_next)
        residuo = abs(f(x_next))
        f_abs_history.append(residuo)

        x_curr = x_next
        if residuo < tol:
            converged = True
            break

    return x_curr, x_history, f_abs_history, converged

print("=" * 60)
print("ESERCIZIO 3: METODO DEL PUNTO FISSO (CASO CRITICO)")
print("Funzione: f(x) = sin(x) - x/2")
print("Funzione di iterazione: g(x) = 2*sin(x)")
print("Nota: |g'(x)| = |2cos(x)|. Converge solo se |2cos(x)| < 1")
print("=" * 60)

initial_points = [0.1, 1.5, 2.0, 3.0]
results = []
tolerance = 1e-6
max_it = 50

for x0 in initial_points:
    print(f"\nTest x0 = {x0}")
    root, x_hist, f_hist, conv = punto_fisso_track(g, x0, tol=tolerance, max_iter=max_it)

    status = "CONVERGUTO" if conv else "NON CONVERGUTO"
    print(f"  -> {status} in {len(f_hist)-1} iterazioni")
    print(f"  -> Punto finale: {root:.10f}")
    print(f"  -> |f(x)| finale: {f_hist[-1]:.2e}")

    results.append({
        'x0': x0,
        'x_hist': x_hist,
        'f_hist': f_hist,
        'root': root,
        'converged': conv
    })

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

x_vals = np.linspace(0, 3.2, 400)
ax1.plot(x_vals, x_vals, 'g--', label='y=x', alpha=0.5)
ax1.plot(x_vals, g(x_vals), 'r-', label='g(x)=2sin(x)')

colors = plt.cm.plasma(np.linspace(0, 0.9, len(results)))

for i, res in enumerate(results):
    x_hist = res['x_hist']
    steps = min(15, len(x_hist))

    cob_x = []
    cob_y = []
    for j in range(steps - 1):
        cob_x.extend([x_hist[j], x_hist[j], x_hist[j+1]])
        cob_y.extend([x_hist[j], x_hist[j+1], x_hist[j+1]])

    ax1.plot(cob_x, cob_y, color=colors[i], alpha=0.7, linewidth=1,
             label=f"Cobweb x0={res['x0']}")

ax1.set_title("Iterazioni di Punto Fisso (Cobweb)")
ax1.set_xlabel("x")
ax1.set_ylabel("g(x)")
ax1.legend()
ax1.grid(True, alpha=0.3)

for i, res in enumerate(results):
    ls = '-' if res['converged'] else '--'
    ax2.semilogy(range(len(res['f_hist'])), res['f_hist'],
                 marker='o', markersize=3, linestyle=ls, color=colors[i],
                 label=f"x0={res['x0']}")

ax2.set_title("Andamento Errore |f(x_k)|")
ax2.set_xlabel("Iterazione k")
ax2.set_ylabel("|f(x_k)| (scala log)")
ax2.grid(True, which='both', alpha=0.3)
ax2.legend()

plt.tight_layout()