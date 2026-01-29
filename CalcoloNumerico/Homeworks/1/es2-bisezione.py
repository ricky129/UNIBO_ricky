import os

os.environ["QT_QPA_PLATFORM_THEME"] = ""
os.environ["QT_STYLE_OVERRIDE"] = "Fusion"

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

test_cases = [(0, 1.5, 1e-6), (0, 1.5, 1e-8), (0.2, 1.2, 1e-6)]
results = []

for a_test, b_test, tol_test in test_cases:
    root, c_hist, f_hist = bisezione_con_tracciamento(f, a_test, b_test, tol_test)
    print(
        f"\nZero trovato in [{a_test}, {b_test}]: {root:.10f} in {len(c_hist)} iterazioni"
    )
    results.append(
        {
            "a": a_test,
            "b": b_test,
            "root": root,
            "c_hist": c_hist,
            "f_hist": f_hist,
            "tol": tol_test,
        }
    )

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

x_plot = np.linspace(-0.5, 2.0, 200)
ax1.plot(x_plot, f(x_plot), "b-", label="f(x)", linewidth=2)
ax1.axhline(0, color="k", linestyle="--", linewidth=0.8)
ax1.axvline(0, color="k", linestyle="--", linewidth=0.8, alpha=0.3)

colors = plt.cm.Set1(np.linspace(0, 1, len(results)))
for i, res in enumerate(results):
    ax1.plot(
        res["root"],
        f(res["root"]),
        "o",
        color=colors[i],
        markersize=8,
        label=f"Zero da [{res['a']}, {res['b']}]",
    )
    ax1.axvline(res["a"], color=colors[i], linestyle=":", alpha=0.3, linewidth=1)
    ax1.axvline(res["b"], color=colors[i], linestyle=":", alpha=0.3, linewidth=1)

ax1.set_title("f(x) = x² - cos(x)", fontsize=12, fontweight="bold")
ax1.set_xlabel("x")
ax1.set_ylabel("f(x)")
ax1.legend()
ax1.grid(True, alpha=0.3)

for i, res in enumerate(results):
    ax2.semilogy(
        range(len(res["f_hist"])),
        res["f_hist"],
        marker="o",
        markersize=4,
        linestyle="-",
        color=colors[i],
        label=f"[{res['a']}, {res['b']}] (tol: {res['tol']})",
    )

ax2.set_title("Convergenza Metodo della Bisezione", fontsize=12, fontweight="bold")
ax2.set_xlabel("Iterazione k")
ax2.set_ylabel("|f(x_k)| (scala log)")
ax2.grid(True, which="both", alpha=0.3)
ax2.legend()

plt.tight_layout()
plt.show()
