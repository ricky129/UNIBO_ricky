import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

A = np.vander(np.linspace(0, 1, 10))
x_star = np.ones(A.shape[1])
b = A @ x_star

def f(x):
    return 0.5 * (np.linalg.norm(A @ x - b) ** 2)

def df(x):
    return A.T @ (A @ x - b)

def df_stochastic(x, indices):

    A_batch = A[indices]
    b_batch = b[indices]
    return A_batch.T @ (A_batch @ x - b_batch)

def GD(f, df, x0, x_true, alpha, rho, c, maxit, tolf, tolx, use_backtracking):
    k = 0
    rel_err, obj_val, grad_norm = [], [], []
    x = x0.copy()
    while k < maxit:
        grad = df(x)
        norm_grad = np.linalg.norm(grad)
        obj_val.append(f(x))
        grad_norm.append(norm_grad)
        rel_err.append(np.linalg.norm(x - x_true) / np.linalg.norm(x_true))

        if norm_grad < tolf:
            break

        alpha_step = alpha
        if use_backtracking:
            while (
                f(x - alpha_step * grad)
                > f(x) - c * alpha_step * np.linalg.norm(grad) ** 2
            ):
                alpha_step *= rho

        x_new = x - alpha_step * grad
        if np.linalg.norm(x_new - x) < tolx:
            x = x_new
            break
        x = x_new
        k += 1
    return x, np.array(rel_err), np.array(obj_val), np.array(grad_norm)

def SGD(f, df_stoch, x0, x_true, alpha, maxit, batch_size, tolf):
    n_samples = len(b)
    k = 0
    rel_err, obj_val, grad_norm = [], [], []
    x = x0.copy()

    while k < maxit:

        indices = np.random.permutation(n_samples)

        for i in range(0, n_samples, batch_size):
            batch_indices = indices[i : i + batch_size]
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
    np.random.seed(42)

    x_true = x_star
    x0 = np.zeros(A.shape[1])

    rho, c, maxit, tolf, tolx = 0.5, 1e-4, 100, 1e-6, 1e-5
    alpha = 0.01
    summary_data = []

    print("\n" + "=" * 70)
    print("CONFRONTO: GRADIENT DESCENT vs STOCHASTIC GRADIENT DESCENT")
    print("=" * 70)

print("\n--- Gradient Descent (Full Batch) ---")
    x_gd, err_gd, val_gd, grad_gd = GD(
        f, df, x0, x_true, alpha, rho, c, maxit, tolf, tolx, use_backtracking=True
    )
    print(f"Iterazioni: {len(err_gd)}")
    print(f"Errore finale: {err_gd[-1]:.6e}")

    summary_data.append(["GD (Full)", alpha, True, len(err_gd), err_gd[-1]])

batch_sizes = [1, 2, 5]
    sgd_results = {}

    for batch_size in batch_sizes:
        print(f"\n--- SGD (batch_size = {batch_size}) ---")
        x_sgd, err_sgd, val_sgd, grad_sgd = SGD(
            f, df_stochastic, x0, x_true, alpha, maxit, batch_size, tolf
        )
        sgd_results[batch_size] = (x_sgd, err_sgd, val_sgd, grad_sgd)
        print(f"Iterazioni (step): {len(err_sgd)}")
        print(f"Errore finale: {err_sgd[-1]:.6e}")

        summary_data.append([f"SGD (batch={batch_size})", alpha, False, len(err_sgd), err_sgd[-1]])

df_results = pd.DataFrame(summary_data)
    df_results.columns = [
        "Metodo",
        "Alpha",
        "Backtracking",
        "Step Totali",
        "Errore Finale",
    ]

    print("\n" + "=" * 30 + " TABELLA RIASSUNTIVA " + "=" * 30)
    print(df_results.to_string(index=False, justify="center"))
    print("=" * 81 + "\n")

fig, axs = plt.subplots(1, 2, figsize=(16, 5))

axs[0].semilogy(err_gd, "b-o", linewidth=2, markersize=4, label="GD (Full Batch)")
    for batch_size in batch_sizes:
        _, err_sgd, _, _ = sgd_results[batch_size]
        axs[0].semilogy(
            err_sgd, "--", linewidth=1.5, label=f"SGD (batch={batch_size})", alpha=0.8
        )

    axs[0].set_title("Errore Relativo", fontsize=12)
    axs[0].set_xlabel("Step")
    axs[0].set_ylabel("||x - x*|| / ||x*||")
    axs[0].grid(True, which="both", linestyle=":", alpha=0.5)
    axs[0].legend()

axs[1].semilogy(val_gd, "b-o", linewidth=2, markersize=4, label="GD (Full Batch)")
    for batch_size in batch_sizes:
        _, _, val_sgd, _ = sgd_results[batch_size]
        axs[1].semilogy(
            val_sgd, "--", linewidth=1.5, label=f"SGD (batch={batch_size})", alpha=0.8
        )

    axs[1].set_title("Valore Funzione Obiettivo", fontsize=12)
    axs[1].set_xlabel("Step")
    axs[1].set_ylabel("f(x)")
    axs[1].grid(True, which="both", linestyle=":", alpha=0.5)
    axs[1].legend()

    plt.tight_layout()