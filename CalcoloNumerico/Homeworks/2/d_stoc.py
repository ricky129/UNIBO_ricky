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
            while (
                f(x0 - alpha * grad)
                > f(x0) - c * alpha * np.linalg.norm(grad) ** 2
            ):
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