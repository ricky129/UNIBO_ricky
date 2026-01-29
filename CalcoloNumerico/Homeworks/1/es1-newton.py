import os

os.environ["QT_QPA_PLATFORM_THEME"] = ""
os.environ["QT_STYLE_OVERRIDE"] = "Fusion"

import numpy as np
from matplotlib import pyplot as plt
from numpy import exp, log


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
    results.append({"x0": x0_t, "f_hist": f_hist, "root": root, "converged": conv})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

x_plot = np.linspace(-0.8, 2.0, 200)
ax1.plot(x_plot, f(x_plot), "b-", label="f(x)")
ax1.axhline(0, color="k", linestyle="--", linewidth=0.8)

colors = plt.cm.Set1(np.linspace(0, 1, len(results)))
for i, res in enumerate(results):
    ax1.plot(
        res["root"],
        f(res["root"]),
        "o",
        color=colors[i],
        label=f"Zero da x0={res['x0']}",
    )

ax1.set_title("f(x) = ln(x+1) - x")
ax1.set_xlabel("x")
ax1.set_ylabel("f(x)")
ax1.legend()
ax1.grid(True, alpha=0.3)

for i, res in enumerate(results):
    ls = "-" if res["converged"] else "--"
    ax2.semilogy(
        range(len(res["f_hist"])),
        res["f_hist"],
        marker="o",
        markersize=4,
        linestyle=ls,
        color=colors[i],
        label=f"x0={res['x0']}",
    )

ax2.set_title("Convergenza Metodo di Newton")
ax2.set_xlabel("Iterazione k")
ax2.set_ylabel("|f(x_k)| (scala log)")
ax2.grid(True, which="both", alpha=0.3)
ax2.legend()

plt.tight_layout()
plt.show()
