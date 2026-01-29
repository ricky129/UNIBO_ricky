import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def f(x):
    if np.any(x <= 0):
        return np.inf
    n = len(x)
    term1 = np.sum((x - np.arange(1, n + 1)) ** 2)
    term2 = np.sum(np.log(x))
    return term1 - term2


def df(x):
    if np.any(x == 0):
        return np.full_like(x, np.inf)
    n = len(x)
    return 2 * (x - np.arange(1, n + 1)) - 1 / x


def x_optimal(n):
    i = np.arange(1, n + 1)
    return (i + np.sqrt(i**2 + 2)) / 2


def backtracking(f, df, x, alpha, rho, c):
    while f(x - alpha * df(x)) > f(x) - c * alpha * np.linalg.norm(df(x)) ** 2:
        alpha *= rho
    return alpha


def GD(f, df, x0, x_true, alpha_init, rho, c, maxit, tolf, tolx, use_backtracking):
    k = 0
    rel_err, obj_val, grad_norm = [], [], []
    x = x0.copy()
    while k < maxit:
        grad = df(x)
        if not np.all(np.isfinite(grad)) or np.linalg.norm(grad) > 1e10:
            print(
                f"Divergenza rilevata all'iterazione {k}. Interruzione per overflow o dominio invalido."
            )
            break

        norm_grad = np.linalg.norm(grad)
        obj_val.append(f(x))
        grad_norm.append(norm_grad)
        rel_err.append(np.linalg.norm(x - x_true) / np.linalg.norm(x_true))

        if norm_grad < tolf:
            print(f"Convergenza raggiunta (tolf) all'iterazione {k}.")
            break

        alpha = alpha_init
        if use_backtracking:
            alpha = backtracking(f, df, x, alpha, rho, c)

        x_new = x - alpha * grad
        if np.linalg.norm(x_new - x) < tolx:
            print(f"Algoritmo terminato per condizione su tolx all'iterazione {k}.")
            x = x_new
            break
        x = x_new
        k += 1
    return x, np.array(rel_err), np.array(obj_val), np.array(grad_norm)


if __name__ == "__main__":
    n = 5
    x_true = x_optimal(n)

    x0 = np.ones(n) * 2.0

    rho, c, maxit, tolf, tolx = 0.5, 1e-4, 8000, 1e-6, 1e-5
    use_backtracking = True

    alpha_values = [0.01, 0.005, 0.1, 0.5]
    all_errors, all_values, all_grads, solutions = [], [], [], []
    summary_data = []

    print("\n" + "=" * 60)
    print("FUNZIONE (f): f(x) = Σ(x_i - i)² - Σln(x_i)")
    print("=" * 60)

    for alpha_init in alpha_values:
        print(f"\n--- Esecuzione con alpha_init = {alpha_init} ---")
        bt_flag = False if alpha_init == 0.5 else use_backtracking

        x_sol, errors, values, grads = GD(
            f, df, x0, x_true, alpha_init, rho, c, maxit, tolf, tolx, bt_flag
        )

        print(f"Soluzione finale (primi 3 elem): {x_sol[:3]}...")
        if len(errors) > 0:
            print(f"Errore finale: {errors[-1]:.6e}")
        print(f"Iterazioni: {len(errors)}")

        all_errors.append(errors)
        all_values.append(values)
        all_grads.append(grads)
        solutions.append(x_sol)

        err_val = errors[-1] if len(errors) > 0 else np.nan
        summary_data.append(["Twos", alpha_init, bt_flag, len(errors), err_val])

    x0_alt = np.arange(1, n + 1, dtype=float) + 0.5
    print(f"\n--- Esecuzione con x0 alternativo (1.5, 2.5, ...) e alpha = 0.01 ---")
    x_sol_alt, err_alt, val_alt, grad_alt = GD(
        f, df, x0_alt, x_true, 0.01, rho, c, maxit, tolf, tolx, use_backtracking
    )

    print(f"Soluzione finale (primi 3 elem): {x_sol_alt[:3]}...")
    if len(err_alt) > 0:
        print(f"Errore finale: {err_alt[-1]:.6e}")
    print(f"Iterazioni: {len(err_alt)}")

    all_errors.append(err_alt)
    all_values.append(val_alt)
    all_grads.append(grad_alt)
    solutions.append(x_sol_alt)

    err_val_alt = err_alt[-1] if len(err_alt) > 0 else np.nan
    summary_data.append(["NearOpt", 0.01, True, len(err_alt), err_val_alt])

    df_results = pd.DataFrame(summary_data)
    df_results.columns = [
        "x_0",
        "alpha",
        "Backtracking",
        "Iterazioni",
        "Errore Finale",
    ]

    print("\n" + "=" * 30 + " TABELLA RIASSUNTIVA " + "=" * 30)
    print(df_results.to_string(index=False, justify="center"))
    print("=" * 81 + "\n")

    plot_labels = [f"α = {a}" for a in alpha_values] + ["α = 0.01 (x0 alt)"]
    fig, axs = plt.subplots(1, 3, figsize=(18, 5))
    titles = [
        "Errore Relativo (Log)",
        "Valore Obiettivo (Log)",
        "Norma Gradiente (Log)",
    ]

    for i in range(len(all_errors)):
        if len(all_errors[i]) == 0:
            continue
        axs[0].plot(all_errors[i], "-", label=plot_labels[i], linewidth=1.2)
        axs[1].plot(all_values[i], "-", label=plot_labels[i], linewidth=1.2)
        axs[2].plot(all_grads[i], "-", label=plot_labels[i], linewidth=0.5, alpha=0.7)

    for i, ax in enumerate(axs):
        ax.set_yscale("log")
        ax.set_title(titles[i])
        ax.set_xlabel("Iterazione")
        ax.grid(True, which="both", linestyle=":", alpha=0.5)
        ax.legend(fontsize="small", loc="upper right")

    plt.tight_layout()
    plt.show()
