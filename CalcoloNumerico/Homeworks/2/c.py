import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def f(x):
    return x[0] ** 4 - x[0] ** 2 + x[1] ** 2


def df(x):
    return np.array([4 * x[0] ** 3 - 2 * x[0], 2 * x[1]])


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
            print(f"Divergenza rilevata all'iterazione {k}. Interruzione per overflow.")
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
    x_true = np.array([1 / np.sqrt(2), 0.0])

    x0 = np.array([0.5, 1.0])
    rho, c, maxit, tolf, tolx = 0.5, 1e-4, 8000, 1e-6, 1e-5
    use_backtracking = True

    alpha_values = [0.1, 0.05, 0.01, 1.5]
    all_errors, all_values, all_grads, solutions = [], [], [], []
    summary_data = []

    print("=" * 60)
    print("FUNZIONE MULTIMODALE: f(x₁,x₂) = x₁⁴ - x₁² + x₂²")
    print("=" * 60)

    for alpha_init in alpha_values:
        print(f"\n--- Esecuzione con alpha_init = {alpha_init} ---")
        bt_flag = False if alpha_init == 1.5 else use_backtracking

        x_sol, errors, values, grads = GD(
            f, df, x0, x_true, alpha_init, rho, c, maxit, tolf, tolx, bt_flag
        )

        print(f"Soluzione finale: {x_sol}")
        if len(errors) > 0:
            print(f"Errore finale: {errors[-1]:.6e}")
        print(f"Iterazioni: {len(errors)}")

        all_errors.append(errors)
        all_values.append(values)
        all_grads.append(grads)
        solutions.append(x_sol)

        err_val = errors[-1] if len(errors) > 0 else np.nan
        summary_data.append([str(x0), alpha_init, bt_flag, len(errors), err_val, x_sol])

    x0_alt1 = np.array([-0.5, -1.0])

    print(f"\n--- Esecuzione con x0 alternativo {x0_alt1} e alpha = 0.1 ---")
    x_sol_alt1, err_alt1, val_alt1, grad_alt1 = GD(
        f, df, x0_alt1, x_true, 0.1, rho, c, maxit, tolf, tolx, use_backtracking
    )

    print(f"Soluzione finale: {x_sol_alt1}")
    if len(err_alt1) > 0:
        print(f"Errore finale: {err_alt1[-1]:.6e}")
    print(f"Iterazioni: {len(err_alt1)}")

    all_errors.append(err_alt1)
    all_values.append(val_alt1)
    all_grads.append(grad_alt1)
    solutions.append(x_sol_alt1)

    err_val_alt1 = err_alt1[-1] if len(err_alt1) > 0 else np.nan
    summary_data.append(
        [str(x0_alt1), 0.1, True, len(err_alt1), err_val_alt1, x_sol_alt1]
    )

    x0_alt2 = np.array([0.1, 0.2])

    print(f"\n--- Esecuzione con x0 alternativo {x0_alt2} e alpha = 0.1 ---")
    x_sol_alt2, err_alt2, val_alt2, grad_alt2 = GD(
        f, df, x0_alt2, x_true, 0.1, rho, c, maxit, tolf, tolx, use_backtracking
    )

    print(f"Soluzione finale: {x_sol_alt2}")
    if len(err_alt2) > 0:
        print(f"Errore finale: {err_alt2[-1]:.6e}")
    print(f"Iterazioni: {len(err_alt2)}")

    all_errors.append(err_alt2)
    all_values.append(val_alt2)
    all_grads.append(grad_alt2)
    solutions.append(x_sol_alt2)

    err_val_alt2 = err_alt2[-1] if len(err_alt2) > 0 else np.nan
    summary_data.append(
        [str(x0_alt2), 0.1, True, len(err_alt2), err_val_alt2, x_sol_alt2]
    )

    df_results = pd.DataFrame(summary_data)
    df_results.columns = [
        "x_0",
        "alpha",
        "Backtracking",
        "Iterazioni",
        "Errore Finale",
        "Soluzione",
    ]

    print("\n" + "=" * 30 + " TABELLA RIASSUNTIVA " + "=" * 30)
    print(df_results.to_string(index=False, justify="center"))
    print("=" * 81 + "\n")

    plot_labels = [f"α = {a}" for a in alpha_values] + [
        "α = 0.1 (x0=-0.5,-1)",
        "α = 0.1 (x0=0.1,0.2)",
    ]
    fig, axs = plt.subplots(1, 4, figsize=(22, 5))
    titles = [
        "Errore Relativo (Log)",
        "Valore Obiettivo (Log)",
        "Norma Gradiente (Log)",
    ]

    all_colors = []
    for i in range(len(all_errors)):
        if len(all_errors[i]) == 0:
            continue
        (line,) = axs[0].plot(all_errors[i], "-", label=plot_labels[i], linewidth=1.2)
        all_colors.append(line.get_color())
        axs[1].plot(all_values[i], "-", label=plot_labels[i], linewidth=1.2)
        axs[2].plot(all_grads[i], "-", label=plot_labels[i], linewidth=0.5, alpha=0.7)

    for i, ax in enumerate(axs[:3]):
        ax.set_yscale("log")
        ax.set_title(titles[i])
        ax.set_xlabel("Iterazione")
        ax.grid(True, which="both", linestyle=":", alpha=0.5)
        ax.legend(fontsize="small", loc="upper right")

    x_range = np.linspace(-1.5, 1.5, 100)
    y_range = np.linspace(-1.5, 1.5, 100)
    X, Y = np.meshgrid(x_range, y_range)
    Z = X**4 - X**2 + Y**2

    ax_contour = axs[3]
    contour = ax_contour.contour(X, Y, Z, levels=np.linspace(0, 2, 20), cmap="viridis")
    ax_contour.clabel(contour, inline=True, fontsize=8)

    for i, sol in enumerate(solutions):
        if np.all(np.isfinite(sol)) and np.linalg.norm(sol) < 10:
            ax_contour.plot(
                sol[0],
                sol[1],
                "o",
                markersize=8,
                label=plot_labels[i],
                color=all_colors[i],
            )

    ax_contour.plot(1 / np.sqrt(2), 0, "g*", markersize=15, label="Minimo 1")
    ax_contour.plot(-1 / np.sqrt(2), 0, "g*", markersize=15, label="Minimo 2")

    ax_contour.set_xlim([-1.5, 1.5])
    ax_contour.set_ylim([-1.5, 1.5])
    ax_contour.set_title("Linee di livello")
    ax_contour.legend(fontsize="x-small", loc="upper left")

    plt.tight_layout()
    plt.show()
