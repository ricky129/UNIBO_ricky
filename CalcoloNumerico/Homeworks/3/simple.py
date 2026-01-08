import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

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

data = pd.read_csv("Salary_dataset.csv")

x = data["YearsExperience"].values
y = data["Salary"].values

x_min, x_max = x.min(), x.max()
x_norm = (x - x_min) / (x_max - x_min)

gradi = [1, 2, 3, 4, 5]

fig, axs = plt.subplots(2, 3, figsize=(16, 10))
axs = axs.flatten()

residui = []

for idx, d_modello in enumerate(gradi):

    X = vandermonde(x_norm, d_modello)

    rk_X = np.linalg.matrix_rank(X)
    print(f"Grado {d_modello}: rango = {rk_X}, atteso = {d_modello + 1}")

    U, s, VT = np.linalg.svd(X, full_matrices=False)

    alpha_svd = np.zeros(X.shape[1])
    for i in range(X.shape[1]):
        alpha_svd = alpha_svd + (U[:, i].T @ y) / s[i] * VT[i, :]

    res_finale = residuo(X, y, alpha_svd)
    residui.append(res_finale)
    print(f"  Residuo: {res_finale:.2e}\n")

    xx_norm = np.linspace(0, 1, 100)
    yy = f(xx_norm, alpha_svd)

    ax = axs[idx]
    ax.scatter(x_norm, y, c="r", s=60, label="Dati reali", alpha=0.7)
    ax.plot(xx_norm, yy, "k--", label=f"Regressione grado {d_modello}", linewidth=2)
    ax.set_xlabel("YearsExperience (normalizzato)")
    ax.set_ylabel("Salary")
    ax.set_title(f"Grado {d_modello} | Residuo: {res_finale:.2e}", fontsize=11)
    ax.legend(fontsize=9)
    ax.grid(True, alpha=0.3)

ax = axs[5]
ax.plot(gradi, residui, "bo-", linewidth=2, markersize=8)
ax.set_xlabel("Grado del polinomio")
ax.set_ylabel("Residuo (sum of squared errors)")
ax.set_title("Andamento del residuo al variare del grado")
ax.grid(True, alpha=0.3)
ax.set_xticks(gradi)

plt.tight_layout()

print("\n" + "=" * 70)
print("COMMENTI SUI RISULTATI")
print("=" * 70)
print(f"\nAnalisi della regressione polinomiale:")
print(f"  - Grado 1 (lineare): modello più semplice")
print(f"  - Grado 2-3: compromesso tra adattamento e complessità")
print(f"  - Grado 4-5: rischio di overfitting con pochi dati")
print(f"\nResidui ottenuti:")
for d, res in zip(gradi, residui):
    print(f"  - Grado {d}: {res:.2e}")