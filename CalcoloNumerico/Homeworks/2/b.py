import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

def f(x):

    return (1 - x[0]) ** 2 + 100 * (x[1] - x[0] ** 2) ** 2

def df(x):

    df_dx1 = -2 * (1 - x[0]) - 400 * x[0] * (x[1] - x[0] ** 2)
    df_dx2 = 200 * (x[1] - x[0] ** 2)
    return np.array([df_dx1, df_dx2])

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
    x0 = np.array([0.0, 0.0])
    x_true = np.array([1.0, 1.0])
    rho, c, maxit, tolf, tolx = 0.5, 1e-4, 8000, 1e-6, 1e-5
    use_backtracking = True

    alpha_values = [0.01, 0.005, 0.001, 0.5]
    all_errors, all_values, all_grads, solutions = [], [], [], []
    summary_data = []

    print(
        "Dato che la funzione converge per tutti i valori di alpha dati, proviamo con un valore troppo grande per cui non convergerà."
    )

    for alpha_init in alpha_values:
        print(f"\n--- Esecuzione con alpha_init = {alpha_init} ---")
        bt_flag = False if alpha_init == 0.5 else use_backtracking

        x_sol, errors, values, grads = GD(
            f, df, x0, x_true, alpha_init, rho, c, maxit, tolf, tolx, bt_flag
        )

        print(f"Soluzione finale: {x_sol}")
        print(f"Errore finale: {errors[-1]:.6e}")
        print(f"Iterazioni: {len(errors)}")

        all_errors.append(errors)
        all_values.append(values)
        all_grads.append(grads)
        solutions.append(x_sol)

        summary_data.append(
            ["[0, 0]", alpha_init, bt_flag, len(errors), errors[-1], x_sol]
        )

    x0_alt = np.array([-0.2, 0.4])
    print(f"\n--- Esecuzione con x0 alternativo {x0_alt} e alpha = 0.001 ---")
    x_sol_alt, err_alt, val_alt, grad_alt = GD(
        f, df, x0_alt, x_true, 0.001, rho, c, maxit, tolf, tolx, use_backtracking
    )

    print(f"Soluzione finale: {x_sol_alt}")
    print(f"Errore finale: {err_alt[-1]:.6e}")
    print(f"Iterazioni: {len(err_alt)}")

    all_errors.append(err_alt)
    all_values.append(val_alt)
    all_grads.append(grad_alt)
    solutions.append(x_sol_alt)
    summary_data.append(
        ["[-0.2, 0.4]", 0.001, True, len(err_alt), err_alt[-1], x_sol_alt]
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

    plot_labels = [f"α = {a}" for a in alpha_values] + ["α = 0.001 (x0 alt)"]
    fig, axs = plt.subplots(1, 4, figsize=(22, 5))
    titles = [
        "Errore Relativo (Log)",
        "Valore Obiettivo (Log)",
        "Norma Gradiente (Log)",
    ]

    all_colors = []
    for i in range(len(all_errors)):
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

    x_range = np.linspace(-0.5, 1.5, 100)
    y_range = np.linspace(-0.5, 1.5, 100)
    X, Y = np.meshgrid(x_range, y_range)
    Z = (1 - X) ** 2 + 100 * (Y - X**2) ** 2

    ax_contour = axs[3]
    contour = ax_contour.contour(X, Y, Z, levels=np.logspace(-1, 3, 20), cmap="viridis")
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

    ax_contour.plot(1, 1, "g*", markersize=15, label="Minimo vero")
    ax_contour.set_xlim([-0.5, 1.5])
    ax_contour.set_ylim([-0.5, 1.5])
    ax_contour.set_title("Linee di livello (Zoom)")
    ax_contour.legend(fontsize="x-small", loc="upper left")

    plt.tight_layout()