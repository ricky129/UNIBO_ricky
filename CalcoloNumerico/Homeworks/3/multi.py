import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

print("=" * 80)
print("REGRESSIONE LINEARE MULTIPLA (SKLEARN) - FEATURE IMPORTANCE")
print("=" * 80)

data = pd.read_csv("day.csv")

print(f"\nDataset shape: {data.shape}")
print(f"Colonne: {data.columns.tolist()}\n")

features = ["temp", "hum", "windspeed", "atemp"]
target = "cnt"

print(f"Features utilizzate: {features}")
print(f"Target: {target}")
print(f"Numero di campioni: {len(data)}\n")

X_raw = data[features].values
y = data[target].values

X_min = X_raw.min(axis=0)
X_max = X_raw.max(axis=0)
X = (X_raw - X_min) / (X_max - X_min)

print(f"Shape della matrice X: {X.shape}")
print(f"Shape di y: {y.shape}\n")

print("=" * 80)
print("REGRESSIONE CON TUTTE LE FEATURE")
print("=" * 80)

model_full = LinearRegression()
model_full.fit(X, y)

y_pred_full = model_full.predict(X)

mse_full = mean_squared_error(y, y_pred_full)
r2_full = r2_score(y, y_pred_full)

print(f"\nCoefficienti:")
print(f"  {'intercetta':15s}: {model_full.intercept_:12.4f}")
for name, coef in zip(features, model_full.coef_):
    print(f"  {name:15s}: {coef:12.4f}")

print(f"\nMetriche:")
print(f"  MSE: {mse_full:.4f}")
print(f"  R²:  {r2_full:.4f}\n")

print("=" * 80)
print("FEATURE IMPORTANCE - ELIMINAZIONE A TURNO")
print("=" * 80)

feature_importance = []

for i in range(len(features)):
    feature_to_remove = features[i]

    X_remaining = np.delete(X, i, axis=1)

    model_reduced = LinearRegression()
    model_reduced.fit(X_remaining, y)

    y_pred = model_reduced.predict(X_remaining)

    mse_without = mean_squared_error(y, y_pred)
    r2_without = r2_score(y, y_pred)

    r2_drop = r2_full - r2_without
    mse_increase = mse_without - mse_full

    feature_importance.append(
        {
            "feature": feature_to_remove,
            "r2_without": r2_without,
            "mse_without": mse_without,
            "r2_drop": r2_drop,
            "mse_increase": mse_increase,
        }
    )

    print(f"\nSenza '{feature_to_remove}':")
    print(f"  MSE: {mse_without:.4f} (aumento: +{mse_increase:.4f})")
    print(f"  R²:  {r2_without:.4f} (calo: -{r2_drop:.4f})")

print("\n" + "=" * 80)
print("RANKING FEATURE PER IMPORTANZA")
print("=" * 80)

feature_importance_sorted = sorted(
    feature_importance, key=lambda x: x["r2_drop"], reverse=True
)

print("\nClassifica (dal più al meno importante):\n")
for rank, item in enumerate(feature_importance_sorted, 1):
    print(
        f"{rank}. {item['feature']:15s} - Calo R²: {item['r2_drop']:.4f} "
        f"| Aumento MSE: {item['mse_increase']:.4f}"
    )

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

feature_names_plot = [item["feature"] for item in feature_importance_sorted]
r2_drops = [item["r2_drop"] for item in feature_importance_sorted]

ax = axes[0]
colors = plt.cm.RdYlGn_r(np.linspace(0.2, 0.8, len(feature_names_plot)))
bars = ax.barh(feature_names_plot, r2_drops, color=colors)
ax.set_xlabel("Calo di R² quando feature è eliminata")
ax.set_title(
    "Feature Importance (LinearRegression)\n(Calo R² = Importanza della feature)"
)
ax.grid(True, alpha=0.3, axis="x")

for i, (bar, val) in enumerate(zip(bars, r2_drops)):
    ax.text(val + 0.002, i, f"{val:.4f}", va="center", fontsize=10, fontweight="bold")

ax = axes[1]
r2_with = [r2_full] * len(feature_names_plot)
r2_without = [item["r2_without"] for item in feature_importance_sorted]

x_pos = np.arange(len(feature_names_plot))
width = 0.35

bars1 = ax.bar(
    x_pos - width / 2, r2_with, width, label="Con feature", color="green", alpha=0.7
)
bars2 = ax.bar(
    x_pos + width / 2, r2_without, width, label="Senza feature", color="red", alpha=0.7
)

ax.set_ylabel("R² Score")
ax.set_title("Confronto R² - Con/Senza Feature")
ax.set_xticks(x_pos)
ax.set_xticklabels(feature_names_plot, rotation=45, ha="right")
ax.legend()
ax.grid(True, alpha=0.3, axis="y")
ax.set_ylim([0, 1])

for bars in [bars1, bars2]:
    for bar in bars:
        height = bar.get_height()
        ax.text(
            bar.get_x() + bar.get_width() / 2.0,
            height,
            f"{height:.3f}",
            ha="center",
            va="bottom",
            fontsize=9,
        )

plt.tight_layout()

print("\n" + "=" * 80)
print("SOMMARIO E INTERPRETAZIONE")
print("=" * 80)

most_important = feature_importance_sorted[0]["feature"]
least_important = feature_importance_sorted[-1]["feature"]

print(
    f"""
 RISULTATI REGRESSIONE LINEARE MULTIPLA (sklearn):

  Modello completo (tutte le features):
    - MSE:  {mse_full:.4f}
    - R²:   {r2_full:.4f}

 FEATURE IMPORTANCE (ordine di importanza):

  1. {most_important:15s} (calo R² = {feature_importance_sorted[0]['r2_drop']:.4f}, MSE +{feature_importance_sorted[0]['mse_increase']:.4f})
  2. {feature_importance_sorted[1]['feature']:15s} (calo R² = {feature_importance_sorted[1]['r2_drop']:.4f}, MSE +{feature_importance_sorted[1]['mse_increase']:.4f})
  3. {feature_importance_sorted[2]['feature']:15s} (calo R² = {feature_importance_sorted[2]['r2_drop']:.4f}, MSE +{feature_importance_sorted[2]['mse_increase']:.4f})
  4. {least_important:15s} (calo R² = {feature_importance_sorted[3]['r2_drop']:.4f}, MSE +{feature_importance_sorted[3]['mse_increase']:.4f})

 INTERPRETAZIONE:

  - {most_important} è la FEATURE PIÙ IMPORTANTE
    (rimuoverla abbassa R² di {feature_importance_sorted[0]['r2_drop']:.4f})

  - {least_important} è la FEATURE MENO IMPORTANTE
    (rimuoverla abbassa R² solo di {feature_importance_sorted[3]['r2_drop']:.4f})
"""
)
