import os

os.environ["QT_QPA_PLATFORM_THEME"] = ""
os.environ["QT_STYLE_OVERRIDE"] = "Fusion"

import numpy as np
from matplotlib import pyplot as plt
from numpy import exp


def f(x):
    return exp(x) - 3 * x


def Df(x):
    return exp(x) - 3


def newton_track(f, Df, x0, tol_res, tol_step, max_iter=20):
    x = x0
    errorestimate = 1.0
    functionestimate = abs(f(x))
    k = 0

    x_history = [x]
    f_history = [functionestimate]

    while (errorestimate >= tol_step or functionestimate >= tol_res) and k < max_iter:
        fx = f(x)
        dfx = Df(x)

        if (
            dfx == 0
        ):  # Punti di minimo o massimo locale: Se scegli un $x_0$ in prossimità di un punto stazionario (dove $f'(x) = 0$), la tangente è quasi orizzontale e il metodo fallisce perché non può calcolare il passo successivo;Bacini di attrazione: Ogni radice ha un "bacino di attrazione". Se scegli un punto iniziale "sopra" un minimo locale, il metodo potrebbe essere "sparato" lontano verso un'altra radice o verso l'infinito invece di convergere a quella desiderata;
            break

        step = fx / dfx
        x -= step

        errorestimate = abs(step)
        functionestimate = abs(f(x))

        x_history.append(x)
        f_history.append(functionestimate)
        k += 1

    converged = functionestimate < tol_res
    return x, x_history, f_history, converged


print("=" * 60)
print("ESERCIZIO 4: METODO DI NEWTON")
print("Funzione: f(x) = exp(x) - 3x")
print("=" * 60)

test_cases = [
    (0.0, 1e-10, 1e-8),
    (1.0, 1e-6, 1e-6),
    (2.0, 1e-12, 1e-10),
    (3.0, 1e-8, 1e-7),
]
results = []
max_it = 20

for x0_test, tol_res, tol_step in test_cases:
    val_df = Df(x0_test)
    print(f"\nTest x0 = {x0_test}, Tol_res: {tol_res}")
    print(f"  -> f'(x0): {val_df:.4f}")

    root, x_hist, f_hist, conv = newton_track(
        f, Df, x0_test, tol_res=tol_res, tol_step=tol_step, max_iter=max_it
    )

    status = "CONVERGENZA" if conv else "DIVERGENZA"
    print(f"  -> {status} in {len(f_hist)-1} iterazioni")
    print(f"  -> Zero approssimato: {root:.10f}")
    print(f"  -> |f(x)| finale: {f_hist[-1]:.2e}")

    results.append(
        {
            "x0": x0_test,
            "tol": tol_res,
            "f_hist": f_hist,
            "root": root,
            "converged": conv,
        }
    )
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

x_plot = np.linspace(-0.5, 3.5, 200)
ax1.plot(x_plot, f(x_plot), "b-", label="f(x)")
ax1.axhline(0, color="k", linestyle="--", linewidth=0.8)

colors = plt.cm.Set1(np.linspace(0, 1, len(results)))
for i, res in enumerate(results):
    ax1.plot(
        res["root"],
        f(res["root"]),
        "o",
        color=colors[i],
        label=f"Zero da x0={res['x0']} (tol: {res['tol']})",
    )

ax1.set_title("f(x) = exp(x) - 3x")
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
        label=f"x0={res['x0']} (tol: {res['tol']})",
    )

ax2.set_title("Convergenza Quadratica (Newton)")
ax2.set_xlabel("Iterazione k")
ax2.set_ylabel("|f(x_k)| (scala log)")
ax2.grid(True, which="both", alpha=0.3)
ax2.legend()

plt.tight_layout()
plt.show()
"""La differenza tra la "lontananza" sulle ascisse e sulle ordinate riguarda il modo in cui misuriamo quanto siamo vicini alla soluzione del problema. Immagina il punto di soluzione come il punto , dove la curva tocca l'asse orizzontale.

Ecco la distinzione matematica:

* **Lontananza sulle ascisse (Errore):** Si riferisce alla distanza orizzontale  tra la tua approssimazione attuale  e la radice vera . È lo scarto "di posizione" sull'asse . Questo è l'errore reale che vorremmo eliminare, ma che non possiamo calcolare esattamente perché non conosciamo il valore di  finché non abbiamo finito;
* **Lontananza sulle ordinate (Residuo):** Si riferisce alla distanza verticale , ovvero semplicemente . È lo scarto tra il valore della funzione nel punto attuale e lo zero. Nei tuoi grafici di convergenza, è proprio questo valore che viene plottato sull'asse delle ordinate per vedere come "precipita" verso il basso man mano che le iterazioni procedono;
* **Relazione tra le due:** Le due misure sono collegate dalla pendenza (derivata) della funzione. Se la funzione è molto ripida, una piccola distanza sulle ascisse produce una grande distanza sulle ordinate; viceversa, se la funzione è quasi piatta, il residuo  potrebbe sembrare piccolissimo anche se sei ancora lontano dalla radice  sulle ascisse.

Nel metodo di Newton che hai implementato in **es4-newton.py**, utilizzi entrambi i criteri per sicurezza: controlli sia che lo spostamento sulle ascisse sia piccolo (`abs(step) < tol_step`), sia che il valore sulle ordinate sia vicino allo zero (`f_val < tol_res`)."""