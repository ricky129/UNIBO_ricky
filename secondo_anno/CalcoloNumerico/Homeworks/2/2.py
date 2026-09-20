import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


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
            break
        norm_grad = np.linalg.norm(grad)
        obj_val.append(f(x))
        grad_norm.append(norm_grad)
        rel_err.append(np.linalg.norm(x - x_true) / np.linalg.norm(x_true))
        if norm_grad < tolf:
            break
        alpha = alpha_init
        if use_backtracking:
            alpha = backtracking(f, df, x, alpha, rho, c)
        x_new = x - alpha * grad
        if np.linalg.norm(x_new - x) < tolx:
            x = x_new
            break
        x = x_new
        k += 1
    return x, np.array(rel_err), np.array(obj_val), np.array(grad_norm)


def SGD(f, df_stoch, x0, x_true, alpha, maxit, batch_size, tolf, n_samples):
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


def run_ex_b():
    print("\n" + "=" * 60 + "\n(b) FUNZIONE DI ROSENBROCK\n" + "=" * 60)
    f = lambda x: (1 - x[0]) ** 2 + 100 * (x[1] - x[0] ** 2) ** 2
    df = lambda x: np.array(
        [-2 * (1 - x[0]) - 400 * x[0] * (x[1] - x[0] ** 2), 200 * (x[1] - x[0] ** 2)]
    )
    x0, x_true = np.array([0.0, 0.0]), np.array([1.0, 1.0])

    fig, axs = plt.subplots(1, 4, figsize=(22, 5))
    fig.suptitle("Esercizio (b): Rosenbrock")
    for alpha in [0.01, 0.005, 0.001]:
        sol, err, val, grd = GD(
            f, df, x0, x_true, alpha, 0.5, 1e-4, 8000, 1e-6, 1e-5, True
        )
        print(f"Alpha: {alpha}, Iter: {len(err)}, Err: {err[-1]:.4e}")
        (line,) = axs[0].semilogy(err, label=f"α={alpha}")
        axs[1].semilogy(val, label=f"α={alpha}")
        axs[2].semilogy(grd, label=f"α={alpha}")
        axs[3].plot(sol[0], sol[1], "o", color=line.get_color(), label=f"α={alpha}")

    X, Y = np.meshgrid(np.linspace(-0.5, 1.5, 100), np.linspace(-0.5, 1.5, 100))
    axs[3].contour(
        X, Y, (1 - X) ** 2 + 100 * (Y - X**2) ** 2, levels=np.logspace(-1, 3, 20)
    )
    for i, t in enumerate(["Errore", "Valore", "Gradiente", "Contour"]):
        axs[i].set_title(t)
        axs[i].grid(True)
        axs[i].legend()
    # plt.show()


def run_ex_c():
    print("\n" + "=" * 60 + "\n(c) FUNZIONE MULTIMODALE\n" + "=" * 60)
    f = lambda x: x[0] ** 4 - x[0] ** 2 + x[1] ** 2
    df = lambda x: np.array([4 * x[0] ** 3 - 2 * x[0], 2 * x[1]])
    x_true = np.array([1 / np.sqrt(2), 0.0])

    fig, axs = plt.subplots(1, 4, figsize=(22, 5))
    fig.suptitle("Esercizio (c): Multimodale")
    for x0 in [np.array([0.5, 1.0]), np.array([-0.5, -1.0]), np.array([0.1, 0.2])]:
        sol, err, val, grd = GD(
            f, df, x0, x_true, 0.1, 0.5, 1e-4, 8000, 1e-6, 1e-5, True
        )
        print(f"Start: {x0}, Sol: {sol}, Iter: {len(err)}")
        (line,) = axs[0].semilogy(err, label=f"x0={x0}")
        axs[1].semilogy(val, label=f"x0={x0}")
        axs[2].semilogy(grd, label=f"x0={x0}")
        axs[3].plot(sol[0], sol[1], "o", color=line.get_color(), label=f"x0={x0}")

    X, Y = np.meshgrid(np.linspace(-1.5, 1.5, 100), np.linspace(-1.5, 1.5, 100))
    axs[3].contour(X, Y, X**4 - X**2 + Y**2, levels=20)
    for i, t in enumerate(["Errore", "Valore", "Gradiente", "Contour"]):
        axs[i].set_title(t)
        axs[i].grid(True)
        axs[i].legend()
    # plt.show()


def run_ex_d():
    print("\n" + "=" * 60 + "\n(d) MINIMI QUADRATI LINEARI\n" + "=" * 60)
    A = np.vander(np.linspace(0, 1, 10))
    b = A @ np.ones(A.shape[1])
    f = lambda x: 0.5 * np.linalg.norm(A @ x - b) ** 2
    df = lambda x: A.T @ (A @ x - b)
    x0, x_true = np.zeros(A.shape[1]), np.ones(A.shape[1])

    fig, axs = plt.subplots(1, 3, figsize=(18, 5))
    fig.suptitle("Esercizio D: Least Squares")

    for alpha in [0.001, 0.0001, 0.01, 0.5]:
        use_bt = False if alpha == 0.5 else True
        sol, err, val, grd = GD(
            f, df, x0, x_true, alpha, 0.5, 1e-4, 8000, 1e-6, 1e-5, use_bt
        )
        print(f"Alpha: {alpha}, Iter: {len(err)}, Err: {err[-1]:.4e}")
        axs[0].semilogy(err, label=f"α={alpha}")
        axs[1].semilogy(val, label=f"α={alpha}")
        axs[2].semilogy(grd, label=f"α={alpha}")

    for i, t in enumerate(["Errore Relativo", "Valore Obiettivo", "Norma Gradiente"]):
        axs[i].set_title(t)
        axs[i].grid(True)
        axs[i].legend()
    # plt.show()


def run_ex_f():
    print("\n" + "=" * 60 + "\n(f) FUNZIONE CON LOGARITMO\n" + "=" * 60)

    def f(x):
        if np.any(x <= 0):
            return np.inf
        n = len(x)
        return np.sum((x - np.arange(1, n + 1)) ** 2) - np.sum(np.log(x))

    def df(x):
        n = len(x)
        return 2 * (x - np.arange(1, n + 1)) - 1 / x

    n = 5
    x_true = (np.arange(1, n + 1) + np.sqrt(np.arange(1, n + 1) ** 2 + 2)) / 2
    x0 = np.ones(n) * 2.0

    fig, axs = plt.subplots(1, 3, figsize=(18, 5))
    fig.suptitle("Esercizio F: Logaritmo")

    for alpha in [0.1, 0.01, 0.005, 0.5]:
        use_bt = False if alpha == 0.5 else True
        sol, err, val, grd = GD(
            f, df, x0, x_true, alpha, 0.5, 1e-4, 8000, 1e-6, 1e-5, use_bt
        )
        print(f"Alpha: {alpha}, Iter: {len(err)}, Err: {err[-1]:.4e}")
        axs[0].semilogy(err, label=f"α={alpha}")
        axs[1].semilogy(val, label=f"α={alpha}")
        axs[2].semilogy(grd, label=f"α={alpha}")

    for i, t in enumerate(["Errore Relativo", "Valore Obiettivo", "Norma Gradiente"]):
        axs[i].set_title(t)
        axs[i].grid(True)
        axs[i].legend()
    # plt.show()


def run_sgd_comparison():
    print("\n" + "=" * 70 + "\nCONFRONTO GD vs SGD (su funzione d)\n" + "=" * 70)
    A = np.vander(np.linspace(0, 1, 10))
    b = A @ np.ones(A.shape[1])
    f = lambda x: 0.5 * np.linalg.norm(A @ x - b) ** 2
    df = lambda x: A.T @ (A @ x - b)
    df_stoch = lambda x, idx: A[idx].T @ (A[idx] @ x - b[idx])
    x0, x_true = np.zeros(A.shape[1]), np.ones(A.shape[1])

    fig, axs = plt.subplots(1, 3, figsize=(18, 5))
    fig.suptitle("Esercizio G: GD vs SGD")
    _, err_g, val_g, grd_g = GD(
        f, df, x0, x_true, 0.001, 0.5, 1e-4, 10000, 1e-12, 1e-12, False
    )
    print(f"GD (Full Batch), Iter: {len(err_g)}, Err: {err_g[-1]:.4e}")
    axs[0].semilogy(err_g, label="GD")
    axs[1].semilogy(val_g, label="GD")
    axs[2].semilogy(grd_g, label="GD")

    for bs in [1, 5, 10]:
        _, err_s, val_s, grd_s = SGD(
            f, df_stoch, x0, x_true, 0.001, 100, bs, 1e-12, len(b)
        )
        print(f"SGD (bs={bs:2d}), Updates: {len(err_s):4d}, Err: {err_s[-1]:.4e}")
        axs[0].semilogy(err_s, label=f"SGD bs={bs}")
        axs[1].semilogy(val_s, label=f"SGD bs={bs}")
        axs[2].semilogy(grd_s, label=f"SGD bs={bs}")

    axs[0].set_title("Errore Relativo")
    axs[1].set_title("Valore Obiettivo")
    axs[2].set_title("Norma Gradiente")
    for ax in axs:
        ax.grid(True)
        ax.legend()
    # plt.show()


if __name__ == "__main__":
    run_ex_b()
    run_ex_c()
    run_ex_d()
    run_ex_f()
    run_sgd_comparison()
