import matplotlib.pyplot as plt
import numpy as np

# from mpl_toolkits.mplot3d import Axes3D

# Definizione della griglia
x = np.linspace(-3, 3, 200)
y = np.linspace(-3, 3, 200)
X, Y = np.meshgrid(x, y)
Z = X**2 + Y**2

# Creazione della figura con due sottografi
fig = plt.figure(figsize=(12, 6))

# --- Grafico 3D ---
ax1 = fig.add_subplot(1, 2, 1, projection='3d')
surf = ax1.plot_surface(X, Y, Z, cmap='viridis', rstride=1, cstride=1, linewidth=0, antialiased=True)
ax1.set_title("Superficie 3D: z = x² + y²")
ax1.set_xlabel("x")
ax1.set_ylabel("y")
ax1.set_zlabel("z")

# --- Grafico 2D con curve di livello ---
ax2 = fig.add_subplot(1, 2, 2)
contours = ax2.contour(X, Y, Z, levels=20, cmap='viridis')
ax2.clabel(contours, inline=True, fontsize=8)
ax2.set_title("Proiezione 2D (curve di livello)")
ax2.set_xlabel("x")
ax2.set_ylabel("y")
ax2.axis('equal')

plt.tight_layout()
plt.show()
