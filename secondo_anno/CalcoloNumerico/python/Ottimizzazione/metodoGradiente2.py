import matplotlib.pyplot as plt
import numpy as np


# ============================================================================
# DEFINIZIONE DELLA FUNZIONE OBIETTIVO E DERIVATA
# ============================================================================
def f(x):
    """Funzione obiettivo multivariata: f(x) = (x-1)^2 + e^x"""
    return (x[0] - 1) ** 2 + np.exp(x[0]) + (x[1]-2)**2

def grad(f, x, eps=1e-5):
    """Gradiente della funzione"""
    grad = np.zeros_like(x)
    for i in range(len(x)):
      x_plus = x.copy()
      x_minus = x.copy()
      x_plus[i] += eps
      x_minus[i] -= eps
      grad[i] = (f(x_plus) - f(x_minus)) / (2*eps)
    return grad

# ============================================================================
# ALGORITMO DI BACKTRACKING
# ============================================================================

def backtracking(f, g, x, alpha=1, rho=0.5, c=1e-4):
    """
    Algoritmo di backtracking per Discesa Gradiente.

    Parameters:
    f       : Funzione obiettivo.
    x       : Iterato x_k.
    alpha   : Stima iniziale di alpha (default 1).
    rho     : Fattore di riduzione (default 0.5).
    c       : Costante delle condizioni di Armijo (default 1e-4).

    Returns:
    alpha   : Learning rate calcolato con backtracking.
    g = numerical_grad(f, x)
    """
    while f(x - alpha * g) > f(x) - c * alpha * np.linalg.norm(g)**2:
        alpha *= rho
    return alpha

# ============================================================================
# METODO DI DISCESA DEL GRADIENTE CON PASSO FISSO
# ============================================================================

def GD_fixed_step(f, x0, x_true, alpha, maxit=100, tolf=1e-6, tolx=1e-6):
    """
    Metodo di discesa del gradiente con passo fisso.

    Parameters:
    f       : Funzione obiettivo che si vuole minimizzare.
    x0      : Valore iniziale dell'algoritmo.
    x_true  : Soluzione esatta (nota solo in fase di test).
    alpha   : Passo fisso che descrive gli step dell'algoritmo.
    maxit   : Numero massimo di iterazioni.
    tolf    : Tolleranza su || grad(f) ||_2.
    tolx    : Tolleranza su || x_{k+1} - x_k ||_2.

    Returns:
    x           : Soluzione trovata.
    rel_err     : Errore relativo ad ogni iterazione.
    obj_val     : Valore della funzione obiettivo ad ogni iterazione.
    grad_norm   : Norma del gradiente ad ogni iterazione.
    iterations  : Numero di iterazioni effettuate.
    """
    k = 0
    rel_err = np.zeros((maxit + 1,))
    obj_val = np.zeros((maxit + 1,))
    grad_norm = np.zeros((maxit + 1,))

    condizione = True
    x = x0
    while condizione:
      g = grad(f, x0)
      # Aggiornamento: x_{k+1} = x_k - alpha * df(x_k)
      x = x0 - alpha * g

      # Calcolo dell'errore e salvataggio
      rel_err[k] = np.linalg.norm(x - x_true) / np.linalg.norm(x_true)
      obj_val[k] = f(x)
      grad_norm[k] = np.linalg.norm(g)

      # Check condizioni di arresto
      condizione = (k < maxit) and (np.linalg.norm(g) > tolf) and (np.linalg.norm(x - x0) > tolx)

      # Se l'algoritmo termina per || x_{k+1} - x_k || < tolx
      if (np.linalg.norm(x - x0) < tolx) and (k < maxit):
          print(f"Algoritmo terminato per condizione su tolx al passo {k}.")

      k += 1
      x0 = x

    # Tagliare i valori inutilizzati delle metriche
    if k < maxit + 1:
        rel_err = rel_err[:k]
        obj_val = obj_val[:k]
        grad_norm = grad_norm[:k]

    return x, rel_err, obj_val, grad_norm, k

# ============================================================================
# METODO DI DISCESA DEL GRADIENTE CON BACKTRACKING
# ============================================================================

def GD_backtracking(f, x0, x_true, maxit=100, tolf=1e-6, tolx=1e-6):
    """
    Metodo di discesa del gradiente con backtracking.

    Parameters:
    f       : Funzione obiettivo che si vuole minimizzare.
    x0      : Valore iniziale dell'algoritmo.
    x_true  : Soluzione esatta (nota solo in fase di test).
    maxit   : Numero massimo di iterazioni.
    tolf    : Tolleranza su || grad(f) ||_2.
    tolx    : Tolleranza su || x_{k+1} - x_k ||_2.

    Returns:
    x           : Soluzione trovata.
    rel_err     : Errore relativo ad ogni iterazione.
    obj_val     : Valore della funzione obiettivo ad ogni iterazione.
    grad_norm   : Norma del gradiente ad ogni iterazione.
    iterations  : Numero di iterazioni effettuate.
    alpha_vals  : Valori di alpha scelti ad ogni iterazione.
    """
    k = 0
    rel_err = np.zeros((maxit + 1,))
    obj_val = np.zeros((maxit + 1,))
    grad_norm = np.zeros((maxit + 1,))
    alpha_vals = np.zeros((maxit + 1,))

    condizione = True
    x = x0
    while condizione:
      g = grad(f, x0)
      # Calcolo del learning rate tramite backtracking
      alpha = backtracking(f, g, x0)
      alpha_vals[k] = alpha

      # Aggiornamento: x_{k+1} = x_k - alpha * df(x_k)
      x = x0 - alpha * g

      # Calcolo dell'errore e salvataggio
      rel_err[k] = np.linalg.norm(x - x_true) / np.linalg.norm(x_true)
      obj_val[k] = f(x)
      grad_norm[k] = np.linalg.norm(g)

      # Check condizioni di arresto
      condizione = (k < maxit) and (np.linalg.norm(g) > tolf) and (np.linalg.norm(x - x0) > tolx)

      if (np.linalg.norm(x - x0) < tolx) and (k < maxit):
          print(f"Algoritmo terminato per condizione su tolx al passo {k}.")

      k += 1
      x0 = x

  # Tagliare i valori inutilizzati delle metriche
    if k < maxit + 1:
        rel_err = rel_err[:k]
        obj_val = obj_val[:k]
        grad_norm = grad_norm[:k]
        alpha_vals = alpha_vals[:k]

    return x, rel_err, obj_val, grad_norm, k, alpha_vals

# ============================================================================
# MAIN: ESECUZIONE DEGLI ALGORITMI
# ============================================================================

if __name__ == "__main__":
    # Parametri comuni
    x0 = np.array([0.0, 0.0])
    x_true = np.array([0.31492, 2.0])
    maxit = 300

    print("=" * 70)
    print("METODO DI DISCESA DEL GRADIENTE")
    print("=" * 70)

    # Test 1: Passo fisso con alpha = 0.01
    print("\n[1] Passo fisso: alpha = 0.01")
    print("-" * 70)
    x_sol1, rel_err1, obj_val1, grad_norm1, it1 = GD_fixed_step(
        f, x0, x_true, alpha=0.01, maxit=maxit
    )
    print(f"Soluzione calcolata: {x_sol1}")
    print(f"Errore relativo: {rel_err1[-1]:.6e}")
    print(f"Iterazioni effettuate: {it1}")

    # Test 2: Passo fisso con alpha = 0.05
    print("\n[2] Passo fisso: alpha = 0.05")
    print("-" * 70)
    x_sol2, rel_err2, obj_val2, grad_norm2, it2 = GD_fixed_step(
        f, x0, x_true, alpha=0.05, maxit=maxit
    )
    print(f"Soluzione calcolata: {x_sol2}")
    print(f"Errore relativo: {rel_err2[-1]:.6e}")
    print(f"Iterazioni effettuate: {it2}")

    # Test 3: Backtracking
    print("\n[3] Backtracking")
    print("-" * 70)
    x_sol3, rel_err3, obj_val3, grad_norm3, it3, alpha_vals = GD_backtracking(
        f, x0, x_true, maxit=maxit
    )
    print(f"Soluzione calcolata: {x_sol3}")
    print(f"Errore relativo: {rel_err3[-1]:.6e}")
    print(f"Iterazioni effettuate: {it3}")
    print(f"Alpha medio: {np.mean(alpha_vals):.6f}")

    # ========================================================================
    # VISUALIZZAZIONE RISULTATI
    # ========================================================================

    fig, axes = plt.subplots(2, 2, figsize=(12, 10))

    # Plot 1: Errore relativo
    ax = axes[0, 0]
    ax.semilogy(np.arange(len(rel_err1)), rel_err1, 'b-', label='alpha=0.01', linewidth=2)
    ax.semilogy(np.arange(len(rel_err2)), rel_err2, 'g-', label='alpha=0.05', linewidth=2)
    ax.semilogy(np.arange(len(rel_err3)), rel_err3, 'r--', label='Backtracking', linewidth=2)
    ax.set_xlabel('Iterazione k')
    ax.set_ylabel('Errore Relativo')
    ax.set_title('Errore Relativo vs Iterazioni')
    ax.grid(True, alpha=0.3)
    ax.legend()

    # Plot 2: Valore della funzione obiettivo
    ax = axes[0, 1]
    ax.semilogy(np.arange(len(obj_val1)), obj_val1, 'b-', label='alpha=0.01', linewidth=2)
    ax.semilogy(np.arange(len(obj_val2)), obj_val2, 'g-', label='alpha=0.05', linewidth=2)
    ax.semilogy(np.arange(len(obj_val3)), obj_val3, 'r--', label='Backtracking', linewidth=2)
    ax.set_xlabel('Iterazione k')
    ax.set_ylabel('f(x_k)')
    ax.set_title('Funzione Obiettivo vs Iterazioni')
    ax.grid(True, alpha=0.3)
    ax.legend()

    # Plot 3: Norma del gradiente
    ax = axes[1, 0]
    ax.semilogy(np.arange(len(grad_norm1)), grad_norm1, 'b-', label='alpha=0.01', linewidth=2)
    ax.semilogy(np.arange(len(grad_norm2)), grad_norm2, 'g-', label='alpha=0.05', linewidth=2)
    ax.semilogy(np.arange(len(grad_norm3)), grad_norm3, 'r--', label='Backtracking', linewidth=2)
    ax.set_xlabel('Iterazione k')
    ax.set_ylabel('|| ∇f(x_k) ||₂')
    ax.set_title('Norma del Gradiente vs Iterazioni')
    ax.grid(True, alpha=0.3)
    ax.legend()

    # Plot 4: Learning rate (backtracking)
    ax = axes[1, 1]
    ax.plot(np.arange(len(alpha_vals)), alpha_vals, 'r-', linewidth=2, marker='o', markersize=4)
    ax.axhline(y=0.01, color='b', linestyle='--', label='alpha=0.01')
    ax.axhline(y=0.05, color='g', linestyle='--', label='alpha=0.05')
    ax.set_xlabel('Iterazione k')
    ax.set_ylabel('α_k (Backtracking)')
    ax.set_title('Learning Rate Adattativo (Backtracking)')
    ax.grid(True, alpha=0.3)
    ax.legend()

    plt.tight_layout()
    plt.show()

    print("\n" + "=" * 70)
    print("Grafici visualizzati con successo!")
    print("=" * 70)
