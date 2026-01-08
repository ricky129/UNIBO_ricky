import os

os.environ['QT_QPA_PLATFORM_THEME'] = ''
os.environ['QT_STYLE_OVERRIDE'] = 'Fusion'

import numpy as np
from matplotlib import pyplot as plt
from numpy import exp

def f(x):
    return exp(x) - 3*x

def Df(x):
    return exp(x) - 3

def newton_track(f, Df, x0, tol_res=1e-7, tol_step=1e-6, max_iter=50):

    x = x0
    x_history = [x]
    f_history = [abs(f(x))]

    converged = False
    for k in range(max_iter):
        fx = f(x)
        dfx = Df(x)

        if dfx == 0:
            print(f"Derivata nulla a x={x}")
            break

        step = fx / dfx
        x_new = x - step

        x_history.append(x_new)
        f_val = abs(f(x_new))
        f_history.append(f_val)

        x = x_new

        if abs(step) < tol_step and f_val < tol_res:
            converged = True
            break

    return x, x_history, f_history, converged

print("=" * 60)
print("ESERCIZIO 4: METODO DI NEWTON")
print("Funzione: f(x) = exp(x) - 3x")
print("=" * 60)

initial_points = [0.0, 1.0, 2.0, 3.0]
results = []
tol_res = 1e-10

for x0 in initial_points:
    print(f"\nTest x0 = {x0}")
    root, x_hist, f_hist, conv = newton_track(f, Df, x0, tol_res=tol_res, max_iter=20)

    status = "CONVERGUTO" if conv else "NON CONVERGUTO"
    print(f"  -> {status} in {len(f_hist)-1} iterazioni")
    print(f"  -> Zero: {root:.10f}")
    print(f"  -> |f(x)|: {f_hist[-1]:.2e}")

    results.append({
        'x0': x0,
        'f_hist': f_hist,
        'root': root
    })

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

x_plot = np.linspace(-0.5, 3.5, 200)
ax1.plot(x_plot, f(x_plot), 'b-', label='f(x)')
ax1.axhline(0, color='k', linestyle='--', linewidth=0.8)

colors = plt.cm.Set1(np.linspace(0, 1, len(results)))
for i, res in enumerate(results):
    ax1.plot(res['root'], f(res['root']), 'o', color=colors[i],
             label=f"Zero da x0={res['x0']}")

ax1.set_title("f(x) = exp(x) - 3x")
ax1.legend()
ax1.grid(True, alpha=0.3)

for i, res in enumerate(results):
    ax2.semilogy(range(len(res['f_hist'])), res['f_hist'],
                 marker='o', markersize=4, linestyle='-', color=colors[i],
                 label=f"x0={res['x0']}")

ax2.set_title("Convergenza Quadratica (Newton)")
ax2.set_xlabel("Iterazione k")
ax2.set_ylabel("|f(x_k)| (scala log)")
ax2.grid(True, which='both', alpha=0.3)
ax2.legend()

plt.tight_layout()