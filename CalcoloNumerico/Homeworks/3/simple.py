import numpy as np
import matplotlib.pyplot as plt
import pandas as pd


# --- FUNZIONI DI SUPPORTO ---
def f(x, alpha):
    d = alpha.shape[0] - 1
    y = np.zeros_like(x)
    for i in range(d + 1):
        y = y + alpha[i] * x**i
    return y


def vandermonde(x, d):
    return np.vander(x, N=d + 1, increasing=True)


def residuo(X, y, alpha):
    return np.linalg.norm(X @ alpha - y) ** 2


# Funzione suggerita dal notebook del prof
def risolvi_svd(x, y, d):
    X = vandermonde(x, d)
    U, s, VT = np.linalg.svd(X, full_matrices=False)
    alpha_svd = np.zeros(X.shape[1])
    for i in range(X.shape[1]):
        alpha_svd += (U[:, i].T @ y) / s[i] * VT[i, :]
    return alpha_svd, residuo(X, y, alpha_svd)


# ==========================================
# 1. PROBLEMA TEST (Dati Sintetici)
# ==========================================
print("--- ESECUZIONE PROBLEMA TEST ---")
d_vero = 3
alpha_vero = np.ones(d_vero + 1)
n_test = 15  # Usiamo meno punti per evidenziare meglio l'overfitting
sigma = 0.1

print(f"Generazione di {n_test} punti con rumore gaussiano (sigma={sigma})...")
print(f"Polinomio vero di grado {d_vero} con coefficienti: {alpha_vero}")

x_test = np.linspace(0, 1, n_test)
y_test = f(x_test, alpha_vero) + np.random.normal(0, sigma, n_test)

# Testiamo i gradi richiesti dal PDF
alpha_under, res_under = risolvi_svd(x_test, y_test, 1)  # Grado 1: Underfit
alpha_ottimo, res_ottimo = risolvi_svd(x_test, y_test, 3)  # Grado 3: Corretto
alpha_over, res_over = risolvi_svd(
    x_test, y_test, 14
)  # Grado 14: Overfit (interpolazione)

# Calcolo errore relativo per il caso ottimo
err_relativo = np.linalg.norm(alpha_ottimo - alpha_vero) / np.linalg.norm(alpha_vero)

print(f"\nRisultati Regressione:")
print(f"  - Grado 1 (Underfit): Residuo = {res_under:.2e}")
print(
    f"  - Grado 3 (Ottimale): Residuo = {res_ottimo:.2e}, Errore relativo dei coefficienti = {err_relativo:.2e}"
)
print(f"  - Grado 14 (Overfit): Residuo = {res_over:.2e} (tende a zero)")

# Plot del Problema Test
xx = np.linspace(0, 1, 100)
plt.figure(figsize=(10, 6))
plt.scatter(x_test, y_test, color="red", label="Dati rumorosi")
plt.plot(xx, f(xx, alpha_vero), "k", lw=2, label=f"Curva vera (grado {d_vero})")
plt.plot(xx, f(xx, alpha_under), "--", label="Underfit (grado 1)")
plt.plot(xx, f(xx, alpha_over), "g", label=f"Overfit (grado {n_test-1})")
plt.title("Verifica Underfit/Overfit su Dati Sintetici")
plt.legend()
plt.grid(True)
plt.show()

# ==========================================
# 2. ANALISI DATASET REALE (Salary)
# ==========================================
print("\n--- ANALISI DATASET KAGGLE ---")
data = pd.read_csv("Salary_dataset.csv")
x = data["YearsExperience"].values
y = data["Salary"].values

# Normalizzazione (Importante per Vandermonde)
x_norm = (x - x.min()) / (x.max() - x.min())

gradi = [1, 2, 3, 4, 5]
fig, axs = plt.subplots(2, 3, figsize=(16, 10))
axs = axs.flatten()
residui = []

for idx, d_modello in enumerate(gradi):
    # Uso della funzione pulita
    alpha_svd, res_finale = risolvi_svd(x_norm, y, d_modello)
    residui.append(res_finale)

    print(f"Grado {d_modello}: Residuo = {res_finale:.2e}")

    xx_plot = np.linspace(0, 1, 100)
    ax = axs[idx]
    ax.scatter(x_norm, y, c="r", s=60, alpha=0.7)
    ax.plot(xx_plot, f(xx_plot, alpha_svd), "k--", linewidth=2)
    ax.set_title(f"Grado {d_modello} | Res: {res_finale:.2e}")
    ax.grid(True, alpha=0.3)

# Plot dei residui nell'ultimo riquadro
axs[5].plot(gradi, residui, "bo-", linewidth=2)
axs[5].set_title("Andamento del Residuo")
axs[5].set_xticks(gradi)
plt.tight_layout()
plt.show()
