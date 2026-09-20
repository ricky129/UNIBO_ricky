import matplotlib.pyplot as plt
import numpy as np
from numpy import cos, exp, log, sin

def newton_track(f, Df, x0, tol_res, tol_step, max_iter=50):
    x = x0
    x_history = [x]
    f_history = [abs(f(x))]
    for k in range(max_iter):
        fx, dfx = f(x), Df(x)
        if dfx == 0:
            break
        step = fx / dfx
        x -= step
        f_val = abs(f(x))
        x_history.append(x)
        f_history.append(f_val)
        if abs(step) < tol_step and f_val < tol_res:
            break
    return x, x_history, f_history, f_val < tol_res

def bisezione_track(f, a, b, tol, max_iter=50):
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

def punto_fisso_track(f, g, x0, tol, max_iter=50):
    x_history, f_history = [x0], [abs(f(x0))]
    x_curr = x0
    for i in range(max_iter):
        try:
            x_next = g(x_curr)
        except (ValueError, OverflowError):
            break
        residuo = abs(f(x_next))
        x_history.append(x_next)
        f_history.append(residuo)
        x_curr = x_next
        if residuo < tol:
            break
    return x_curr, x_history, f_history

def run_ex1():
    print("" + "=" * 60)
    print("ESERCIZIO 1: METODO DI NEWTON")
    print("=" * 60)
    f = lambda x: log(x + 1) - x
    Df = lambda x: 1 / (x + 1) - 1
    test_cases = [(0.5, 1e-7, 1e-7), (-0.5, 1e-7, 1e-7), (1.5, 1e-7, 1e-7)]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    fig.suptitle("Esercizio 1: Newton")
    x_plot = np.linspace(-0.8, 2.0, 200)
    ax1.plot(x_plot, f(x_plot), label="f(x)")
    ax1.axhline(0, color="k", linestyle="--")

    for x0, tr, ts in test_cases:
        root, x_h, f_h, conv = newton_track(f, Df, x0, tr, ts)
        print(
            f"x0={x0}: {'CONVERGE' if conv else 'FALLISCE'}, Zero: {root:.10f}, Iter: {len(f_h)-1}"
        )
        ax1.plot(root, f(root), "o", label=f"x0={x0}")
        ax2.semilogy(f_h, "-o", markersize=4, label=f"x0={x0}")

    ax1.set_title("f(x) = ln(x + 1) - x")
    ax2.set_title("Andamento Errore |f(x_k)|")
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    ax2.legend()
    ax2.grid(True, which="both", alpha=0.3)
    plt.tight_layout()
    plt.show()

def run_ex2():
    print("" + "=" * 60)
    print("ESERCIZIO 2: METODO DELLA BISEZIONE")
    print("=" * 60)
    f = lambda x: x**2 - cos(x)
    test_cases = [(0, 1.5, 1e-6), (0, 1.5, 1e-8), (0.2, 1.2, 1e-6)]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    fig.suptitle("Esercizio 2: Bisezione")
    x_plot = np.linspace(-0.5, 2.0, 200)
    ax1.plot(x_plot, f(x_plot), label="f(x)", linewidth=2)
    ax1.axhline(0, color="k", linestyle="--")

    for a, b, tol in test_cases:
        root, c_h, f_h = bisezione_track(f, a, b, tol)
        print(f"[{a}, {b}], tol={tol}: Zero: {root:.10f}, Iter: {len(c_h)}")
        ax1.plot(root, f(root), "o", label=f"[{a},{b}]")
        ax2.semilogy(f_h, "-o", markersize=4, label=f"[{a},{b}] tol={tol}")

    ax1.set_title("f(x) = x^2 - cos(x)")
    ax2.set_title("Andamento Errore |f(x_k)|")
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    ax2.legend()
    ax2.grid(True, which="both", alpha=0.3)
    plt.tight_layout()
    plt.show()

def run_ex3():
    print("" + "=" * 60)
    print("ESERCIZIO 3: METODO DEL PUNTO FISSO")
    print("=" * 60)
    f = lambda x: sin(x) - x / 2
    g = lambda x: 2 * sin(x)
    test_cases = [(0.1, 1e-6), (1.5, 1e-6), (2.0, 1e-6), (3.0, 1e-6), (0.01, 1e-12)]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    fig.suptitle("Esercizio 3: Punto Fisso")
    x_vals = np.linspace(0, 3.2, 400)
    ax1.plot(x_vals, x_vals, "g--", label="y=x", alpha=0.5)
    ax1.plot(x_vals, g(x_vals), "r-", label="g(x)")

    for x0, tol in test_cases:
        root, x_h, f_h = punto_fisso_track(f, g, x0, tol)
        conv = f_h[-1] < tol
        print(
            f"x0={x0}, tol={tol}: {'CONVERGE' if conv else 'DIVERGE'}, Zero: {root:.10f}, Iter: {len(f_h)-1}"
        )

        steps = min(15, len(x_h))
        cob_x, cob_y = [], []
        for j in range(steps - 1):
            cob_x.extend([x_h[j], x_h[j], x_h[j + 1]])
            cob_y.extend([x_h[j], x_h[j + 1], x_h[j + 1]])
        ax1.plot(cob_x, cob_y, alpha=0.7, linewidth=1, label=f"x0={x0}")
        ax2.semilogy(f_h, "-o", markersize=3, label=f"x0={x0}")

    ax1.set_title("Iterazioni di Punto Fisso (Cobweb plot)")
    ax2.set_title("Andamento Errore |f(x_k)|")
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    ax2.legend()
    ax2.grid(True, which="both", alpha=0.3)
    plt.tight_layout()
    plt.show()

def run_ex4():
    print("" + "=" * 60)
    print("ESERCIZIO 4: METODO DI NEWTON")
    print("=" * 60)
    f = lambda x: exp(x) - 3 * x
    Df = lambda x: exp(x) - 3
    test_cases = [
        (0.0, 1e-10, 1e-8),
        (1.0, 1e-6, 1e-6),
        (2.0, 1e-12, 1e-10),
        (3.0, 1e-8, 1e-7),
    ]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    fig.suptitle("Esercizio 4: Newton (exp(x)-3x)")
    x_plot = np.linspace(-0.5, 3.5, 200)
    ax1.plot(x_plot, f(x_plot), label="f(x)")
    ax1.axhline(0, color="k", linestyle="--")

    for x0, tr, ts in test_cases:
        root, x_h, f_h, conv = newton_track(f, Df, x0, tr, ts, max_iter=20)
        print(
            f"x0={x0}: {'CONVERGE' if conv else 'FALLISCE'}, Zero: {root:.10f}, Iter: {len(f_h)-1}"
        )
        ax1.plot(root, f(root), "o", label=f"x0={x0}")
        ax2.semilogy(f_h, "-o", markersize=4, label=f"x0={x0}")

    ax1.set_title("f(x) = exp(x) - 3 * x")
    ax2.set_title("Andamento Errore |f(x_k)|")
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    ax2.legend()
    ax2.grid(True, which="both", alpha=0.3)
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    run_ex1()
    run_ex2()
    run_ex3()
    run_ex4()