import os

os.environ['QT_QPA_PLATFORM_THEME'] = ''
os.environ['QT_STYLE_OVERRIDE'] = 'Fusion'

import matplotlib.pyplot as plt
import numpy as np
from numpy import log

def f(x):
    return log(x + 1) - x

def bisezione_con_tracciamento(f, a, b, tol=1e-6, max_iter=100):

    c_history = []
    f_history = []

    if f(a) * f(b) > 0:
        print(f"ATTENZIONE: f({a}) e f({b}) hanno lo stesso segno. La bisezione potrebbe fallire o convergere a un estremo.")

    c = a
    for i in range(max_iter):
        c = a + (b - a) / 2
        val_c = f(c)

        c_history.append(c)
        f_history.append(abs(val_c))

        if abs(val_c) < tol:
            break

        if f(a) * val_c < 0:
            b = c
        else:
            a = c

    return c, c_history, f_history

print("=" * 60)
print("ESERCIZIO 1: METODO DELLA BISEZIONE")
print("Funzione: f(x) = ln(x + 1) - x")
print("=" * 60)

test_intervals = [
    (-0.5, 1.5),
    (-0.9, 0.5),
    (-0.1, 0.1)
]

results = []

for a_test, b_test in test_intervals:
    print(f"\nTest Intervallo [{a_test}, {b_test}]")
    root, c_hist, f_hist = bisezione_con_tracciamento(f, a_test, b_test, tol=1e-8, max_iter=50)

    print(f"  -> Iterazioni: {len(c_hist)}")
    print(f"  -> Zero approssimato: {root:.10f}")
    print(f"  -> |f(zero)|: {f_hist[-1]:.2e}")

    results.append({
        'interval': f"[{a_test}, {b_test}]",
        'c_hist': c_hist,
        'f_hist': f_hist,
        'root': root
    })

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

x_plot = np.linspace(-0.95, 2.0, 400)
y_plot = f(x_plot)

ax1.plot(x_plot, y_plot, 'b-', label='f(x) = ln(x+1) - x')
ax1.axhline(y=0, color='k', linestyle='--', linewidth=0.8)
ax1.axvline(x=0, color='k', linestyle='--', linewidth=0.8)
ax1.set_title('Studio di funzione')
ax1.set_xlabel('x')
ax1.set_ylabel('f(x)')
ax1.grid(True, alpha=0.3)

colors = ['r', 'g', 'm']
for i, res in enumerate(results):
    ax1.plot(res['root'], f(res['root']), marker='o', color=colors[i],
             label=f"Root {res['interval']}")

ax1.legend()

for i, res in enumerate(results):
    ax2.semilogy(range(1, len(res['f_hist']) + 1), res['f_hist'],
                 marker='.', color=colors[i], linestyle='-',
                 label=f"Int {res['interval']}")

ax2.set_title('Convergenza |f(c_k)|')
ax2.set_xlabel('Iterazione k')
ax2.set_ylabel('|f(c_k)| (log scale)')
ax2.grid(True, which='both', alpha=0.3)
ax2.legend()

plt.tight_layout()