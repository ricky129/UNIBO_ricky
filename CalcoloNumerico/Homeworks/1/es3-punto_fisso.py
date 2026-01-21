import os

os.environ['QT_QPA_PLATFORM_THEME'] = ''
os.environ['QT_STYLE_OVERRIDE'] = 'Fusion'

import numpy as np
from matplotlib import pyplot as plt
from numpy import sin, cos

def f(x):
    return sin(x) - x / 2

def g(x):
    return 2 * sin(x)

def dg(x):
    return 2 * cos(x)

def punto_fisso_track(g, x0, tol, iterations):
    x_history = [x0]
    f_history = [abs(f(x0))]
    x_k = x0

    for i in range(iterations):
        try:
            g_x_k = g(x_k)
        except (ValueError, OverflowError):
            print(f"Errore matematico o overflow a x={x_k}")
            break

        residuo = abs(f(g_x_k))
        x_history.append(g_x_k)
        f_history.append(residuo)

        x_k = g_x_k
        if residuo < tol: break

    return x_k, x_history, f_history

print("=" * 60)
print("ESERCIZIO 3: METODO DEL PUNTO FISSO (CASO CRITICO)")
print("Funzione: f(x) = sin(x) - x/2")
print("Funzione di iterazione: g(x) = 2*sin(x)")
print("=" * 60)

test_cases = [(0.1, 1e-6), (1.5, 1e-6), (2.0, 1e-6), (3.0, 1e-6), (0.01, 1e-12)]
results = []
max_it = 50

for x0_test, tol_test in test_cases:
    val_dg = abs(dg(x0_test))
    conv_check = "Garantita" if val_dg < 1 else "Non garantita"
    
    print(f"\nTest x0 = {x0_test}, Tol: {tol_test}")
    print(f"  -> |g'(x0)|: {val_dg:.4f} ({conv_check})")
    
    root, x_hist, f_hist = punto_fisso_track(g, x0_test, tol=tol_test, iterations=max_it)

    converged = f_hist[-1] < tol_test
    status = "CONVERGENZA" if converged else "DIVERGENZA"
    
    print(f"  -> {status} in {len(f_hist)-1} iterazioni")
    print(f"  -> Punto finale: {root:.10f}")
    print(f"  -> |f(x)| finale: {f_hist[-1]:.2e}")

    results.append({
        "x0": x0_test, 
        "tol": tol_test, 
        "x_hist": x_hist, 
        "f_hist": f_hist, 
        "root": root,
        "dg0": val_dg,
        "converged": converged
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
             label=f"Cobweb x0={res['x0']} (tol: {res['tol']})")

ax1.set_title("Iterazioni di Punto Fisso (Cobweb plot)")
ax1.set_xlabel("x")
ax1.set_ylabel("g(x)")
ax1.legend()
ax1.grid(True, alpha=0.3)

for i, res in enumerate(results):
    ls = '-' if res['converged'] else '--'
    ax2.semilogy(range(len(res["f_hist"])), res["f_hist"],
                 marker='o', markersize=3, linestyle=ls, color=colors[i],
                 label=f"x0={res['x0']} (tol: {res['tol']})")

ax2.set_title("Andamento Errore |f(x_k)|")
ax2.set_xlabel("Iterazione k")
ax2.set_ylabel("|f(x_k)| (scala log)")
ax2.grid(True, which='both', alpha=0.3)
ax2.legend()

plt.tight_layout()
plt.show()

"""
1. Divergenza locale vs. Convergenza globaleDallo zero "scappa": lo zero ($x=0$) è un punto fisso instabile (repulsivo) perché $|g'(0)| = 2 > 1$. Partendo da $0.01$, il metodo inizialmente si allontana dallo zero (quindi "diverge" rispetto allo zero);Verso $\alpha$ "cade": una volta allontanatosi abbastanza dallo zero, il punto viene catturato dal bacino di attrazione della seconda radice ($\alpha \approx 1.895$), che invece è stabile.2. Il "fallimento" tecnico della tolleranzaIl terminale scrive "DIVERGENZA" (o "NON CONVERGUTO") solo perché il codice esegue un controllo binario:Tolleranza richiesta: $10^{-12}$;Errore finale ottenuto: $2.61 \times 10^{-10}$;Risultato: dato che $2.61 \times 10^{-10} > 10^{-12}$, il ciclo termina per max_iter raggiunto e non perché ha soddisfatto la tua condizione di precisione."""