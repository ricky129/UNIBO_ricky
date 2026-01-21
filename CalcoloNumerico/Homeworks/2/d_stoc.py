import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Definizione del sistema: A è la matrice delle caratteristiche (Vandermonde),
# x_star è il vettore dei parametri veri, b è il target (osservazioni).
A = np.vander(np.linspace(0, 1, 10))
x_star = np.ones(A.shape[1])
b = A @ x_star


def f(x):
    # La funzione obiettivo è la somma dei residui quadratici (SSR).
    # Matematicamente: 0.5 * sum((predizione_i - osservazione_i)^2).
    # Rappresenta l'errore totale del modello rispetto ai dati.
    return 0.5 * (np.linalg.norm(A @ x - b) ** 2)


def df(x):
    # Gradiente esatto (Full Batch): derivata della somma dei residui.
    # Corrisponde alla sommatoria di tutti i gradienti individuali.
    return A.T @ (A @ x - b)


def df_stochastic(x, indices):
    # Gradiente stocastico calcolato su un mini-batch.
    # A_batch @ x - b_batch: calcola il vettore dei residui per il batch selezionato;
    # A_batch.T @ residui: esegue la sommatoria dei gradienti individuali del batch;
    # Nota: non essendoci divisione per len(indices), il risultato è una SOMMATORIA, non una media.
    A_batch = A[indices]
    b_batch = b[indices]
    return A_batch.T @ (A_batch @ x - b_batch)


def backtracking(f, df, x, alpha, rho, c):
    while f(x - alpha * df(x)) > f(x) - c * alpha * np.linalg.norm(df(x)) ** 2:
        alpha *= rho
    return alpha


def GD(f, df, x0, x_true, alpha, rho, c, maxit, tolf, tolx, use_backtracking):
    k = 0
    rel_err, obj_val, grad_norm = [], [], []
    while k < maxit:
        grad = df(x0)
        norm_grad = np.linalg.norm(grad)
        obj_val.append(f(x0))
        grad_norm.append(norm_grad)
        rel_err.append(np.linalg.norm(x0 - x_true) / np.linalg.norm(x_true))

        if norm_grad < tolf:
            break

        if use_backtracking:
            # Ricerca lineare (Armijo) per ottimizzare il passo alpha.
            while f(x0 - alpha * grad) > f(x0) - c * alpha * np.linalg.norm(grad) ** 2:
                alpha *= rho

        x = x0 - alpha * grad
        if np.linalg.norm(x - x0) < tolx:
            x0 = x
            break
        k += 1
        x0 = x
    return x0, np.array(rel_err), np.array(obj_val), np.array(grad_norm)


def SGD(f, df_stoch, x0, x_true, alpha, maxit, batch_size, tolf):
    n_samples = len(b)
    k = 0
    rel_err, obj_val, grad_norm = [], [], []
    x = x0.copy()

    while k < maxit:
        # Permutazione casuale dei dati all'inizio di ogni epoca.
        indices = np.random.permutation(n_samples)

        for i in range(0, n_samples, batch_size):
            batch_indices = indices[i : i + batch_size]
            # Il gradiente qui è la somma dei gradienti dei residui del mini-batch.
            grad = df_stoch(x, batch_indices)
            norm_grad = np.linalg.norm(grad)

            obj_val.append(f(x))
            grad_norm.append(norm_grad)
            rel_err.append(np.linalg.norm(x - x_true) / np.linalg.norm(x_true))

            if norm_grad < tolf:
                return x, np.array(rel_err), np.array(obj_val), np.array(grad_norm)

            x = x - alpha * grad

        k += 1

    return x, np.array(rel_err), np.array(obj_val), np.array(grad_norm)


if __name__ == "__main__":
    x_true = x_star
    x0 = np.zeros(A.shape[1])

    rho, c, maxit, tolf, tolx = 0.5, 1e-4, 100, 1e-6, 1e-5
    alpha = 0.001

    all_errors, all_values, all_grads = [], [], []
    summary_data = []

    print("\n" + "=" * 70)
    print("CONFRONTO GD vs SGD - LEAST SQUARES LINEARE")
    print("=" * 70 + "\n")

    # GD (full batch)
    print("--- GRADIENT DESCENT (Full Batch) ---")
    x_gd, err_gd, val_gd, grad_gd = GD(
        f, df, x0.copy(), x_true, alpha, rho, c, 8000, tolf, tolx, True
    )
    print(f"Soluzione (primi 3 elem): {x_gd[:3]}...")
    if len(err_gd) > 0:
        print(f"Errore finale: {err_gd[-1]:.6e}")
    print(f"Iterazioni: {len(err_gd)}\n")

    all_errors.append(err_gd)
    all_values.append(val_gd)
    all_grads.append(grad_gd)
    summary_data.append(
        ["x0=0", "GD", 10, len(err_gd), err_gd[-1] if len(err_gd) > 0 else np.nan]
    )

    # SGD con vari batch size
    batch_sizes = [1, 2, 5, 10]
    for bs in batch_sizes:
        print(f"--- SGD (batch_size={bs}) ---")

        x_sgd, err_sgd, val_sgd, grad_sgd = SGD(
            f, df_stochastic, x0.copy(), x_true, alpha, 100, bs, tolf
        )

        print(f"Soluzione (primi 3 elem): {x_sgd[:3]}...")
        if len(err_sgd) > 0:
            print(f"Errore finale: {err_sgd[-1]:.6e}")
        print(f"Iterazioni (aggiornamenti): {len(err_sgd)}\n")

        all_errors.append(err_sgd)
        all_values.append(val_sgd)
        all_grads.append(grad_sgd)

        err_val = err_sgd[-1] if len(err_sgd) > 0 else np.nan
        summary_data.append([f"x0=0", f"SGD(bs={bs})", 100, len(err_sgd), err_val])

    df_results = pd.DataFrame(summary_data)
    df_results.columns = [
        "x_0",
        "Metodo",
        "Epoche/Maxit",
        "Aggiornamenti",
        "Errore Finale",
    ]

    print("=" * 80)
    print("TABELLA RIASSUNTIVA")
    print("=" * 80)
    print(df_results.to_string(index=False, justify="center"))
    print("=" * 80 + "\n")

    plot_labels = ["GD (Full Batch)"] + [f"SGD (bs={bs})" for bs in batch_sizes]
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
        axs[2].plot(all_grads[i], "-", label=plot_labels[i], linewidth=0.8, alpha=0.8)

    for i, ax in enumerate(axs):
        ax.set_yscale("log")
        ax.set_title(titles[i])
        ax.set_xlabel("Iterazione")
        ax.grid(True, which="both", linestyle=":", alpha=0.5)
        ax.legend(fontsize="small", loc="upper right")

    plt.tight_layout()
    plt.show()
