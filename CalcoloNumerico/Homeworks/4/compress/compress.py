import numpy as np
import os
import matplotlib.pyplot as plt
from PIL import Image

plt.rcParams.update({'font.size': 10})

try:
    img = Image.open("Homeworks/4/compress/parrot.jpg").convert("L")
except FileNotFoundError:
    print("Errore: 'parrot.jpg' non trovata.")
    exit(1)

A = np.array(img, dtype=np.float32)
del img

print(f"Dimensioni immagine: {A.shape}")
m, n = A.shape

U, sigma, Vt = np.linalg.svd(A, full_matrices=False)

print(f"Rango(A): {len(sigma)}")
print(f"Sigma (primi 10): {sigma[:10]}")

p_values = [5, 20, 50, 100]

norm_A_2 = sigma[0]

max_rank = len(sigma)
p_range = np.arange(1, max_rank)

errors_all = sigma[p_range] / norm_A_2

compressions_all = (1 / p_range) * min(m, n) - 1

A_p_dict = {}
errors_dict = {}
compressions_dict = {}

print("\nRisultati per i valori di p scelti:")
print("-" * 80)
print(f"{ 'p':>5} | {'Errore Relativo (Norma 2)':>25} | {'Fattore Compressione':>20}")
print("-" * 80)

for p in p_values:
    if p >= max_rank:
        continue

    A_p = U[:, :p] @ np.diag(sigma[:p]) @ Vt[:p, :]
    A_p_clipped = np.clip(A_p, 0, 255)
    A_p_dict[p] = A_p_clipped

    idx = p - 1
    error = errors_all[idx]
    compression = compressions_all[idx]

    errors_dict[p] = error
    compressions_dict[p] = compression

    print(f"{p:5d} | {error:25.6f} | {compression:20.6f}")

print("-" * 80)

fig_img, axes = plt.subplots(1, len(p_values) + 1, figsize=(16, 5))

axes[0].imshow(A, cmap="gray")
axes[0].set_title("Originale")
axes[0].axis("off")

for idx, p in enumerate(p_values):
    if p in A_p_dict:
        axes[idx+1].imshow(A_p_dict[p], cmap="gray")
        axes[idx+1].set_title(f"p={p}\nErr={errors_dict[p]:.4f}")
        axes[idx+1].axis("off")

plt.tight_layout()

fig_plots, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

ax1.plot(p_range, errors_all, 'b-', linewidth=2, label='Errore Relativo (Norma 2)')
ax1.scatter(p_values, [errors_dict[p] for p in p_values], color='red', zorder=5)
for p in p_values:
    ax1.annotate(f"p={p}", (p, errors_dict[p]), xytext=(5, 5), textcoords='offset points')

ax1.set_xlabel('p (valori singolari mantenuti)')
ax1.set_ylabel(r'$\|A - A_p\|_2 / \|A\|_2$')
ax1.set_title('Errore Relativo vs p')
ax1.grid(True, which="both", ls="-", alpha=0.5)
ax1.set_yscale('log')
ax1.legend()

ax2.plot(p_range, compressions_all, 'g-', linewidth=2, label='Fattore Compressione')
ax2.scatter(p_values, [compressions_dict[p] for p in p_values], color='red', zorder=5)

ax2.set_xlabel('p')
ax2.set_ylabel(r'$c_p = \frac{1}{p}\min(m,n) - 1$')
ax2.set_title('Fattore di Compressione vs p')
ax2.grid(True, which="both", ls="-", alpha=0.5)
ax2.legend()

plt.tight_layout()

print("\nGenerazione grafici completata.")