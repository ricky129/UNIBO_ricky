import matplotlib.pyplot as plt
import numpy as np


# --- 1. Definizione della funzione obiettivo e del suo gradiente ---
def f(x):
    return (x - 1) ** 2 + np.exp(x)

def df(x):
    return 2 * (x - 1) + np.exp(x)

# --- 2. Algoritmo di Backtracking ---
def backtracking(f, df, x, alpha=1, rho=0.5, c=1e-4):
    """
    Determina il passo alpha che soddisfa la condizione di Armijo.
    """
    while f(x - alpha * df(x)) > f(x) - c * alpha * np.linalg.norm(df(x))**2:
        alpha *= rho
    return alpha

# --- 3. Algoritmo Gradient Descent (GD) ---
def GD(f, df, x0, x_true, alpha_init=1.0, maxit=100, tolf=1e-6, tolx=1e-6, use_backtracking=True):
    # Inizializzazione metriche
    k = 0
    rel_err = []
    obj_val = []
    grad_norm = []

    x = x0

    while k < maxit:
        # Calcolo del gradiente corrente
        grad = df(x)
        norm_grad = np.linalg.norm(grad)

        # Salvataggio metriche
        obj_val.append(f(x))
        grad_norm.append(norm_grad)
        rel_err.append(np.linalg.norm(x - x_true) / np.linalg.norm(x_true))

        # Criterio di arresto sulla norma del gradiente
        if norm_grad < tolf:
            print(f"Convergenza raggiunta (tolf) all'iterazione {k}.")
            break

        # Scelta del passo alpha
        alpha = alpha_init
        if use_backtracking: alpha = backtracking(f, df, x, alpha=alpha_init)

        # Aggiornamento della soluzione
        x_new = x - alpha * grad

        # Criterio di arresto sulla differenza tra iterati (funzione piatta)
        if np.linalg.norm(x_new - x) < tolx:
            print(f"Algoritmo terminato per condizione su tolx all'iterazione {k}.")
            x = x_new
            break

        x = x_new
        k += 1

    return x, np.array(rel_err), np.array(obj_val), np.array(grad_norm)

# --- 4. Main Script ---
if __name__ == "__main__":
    # Parametri iniziali
    x0 = 0
    x_true = 0.31492
    maxit = 100

    # Esecuzione con Backtracking
    x_sol, errors, values, grads = GD(f, df, x0, x_true, use_backtracking=True)

    print(f"Soluzione finale: {x_sol:.6f}")
    print(f"Errore finale: {errors[-1]:.6e}")

    # Visualizzazione Risultati
    fig, axs = plt.subplots(1, 3, figsize=(15, 5))

    axs[0].plot(errors, 'r-o', markersize=4)
    axs[0].set_title("Errore Relativo")
    axs[0].grid(True)

    axs[1].plot(values, 'b-o', markersize=4)
    axs[1].set_title("Valore Funzione Obiettivo")
    axs[1].grid(True)

    axs[2].plot(grads, 'g-o', markersize=4)
    axs[2].set_title("Norma del Gradiente")
    axs[2].grid(True)

    plt.tight_layout()
    plt.show()
