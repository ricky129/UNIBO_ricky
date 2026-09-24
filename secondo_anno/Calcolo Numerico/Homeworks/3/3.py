import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import os
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def risolvi_svd(x, y, d):
    X = np.vander(x, N=d + 1, increasing=True)
    U, s, VT = np.linalg.svd(X, full_matrices=False)
    alpha = np.zeros(X.shape[1])
    for i in range(X.shape[1]):
        alpha += (U[:, i].T @ y) / s[i] * VT[i, :]
    residuo = np.linalg.norm(X @ alpha - y) ** 2
    return alpha, residuo

def genera_dati(n, d_vero, sigma=0.1):
    x = np.linspace(0, 1, n)
    alpha_vero = np.ones(d_vero + 1)
    y = np.polyval(alpha_vero[::-1], x) + np.random.normal(0, sigma, n)
    return x, y

def run_exercise_1():
    print("\n" + "="*60 + "\nESERCIZIO 1: VARIAZIONE N e D\n" + "="*60)
    scenari = [(15, 3), (30, 5)] 
    
    for i, (n, d_v) in enumerate(scenari):
        plt.figure(figsize=(10, 6))
        x, y = genera_dati(n, d_v)
        plt.scatter(x, y, color='black', label=f'Dati (n={n}, d_v={d_v})')
        x_plot = np.linspace(0, 1, 100)
        
        for d_test in [1, d_v, n-1]:
            alpha, res = risolvi_svd(x, y, d_test)
            y_plot = np.polyval(alpha[::-1], x_plot)
            plt.plot(x_plot, y_plot, label=f'Grado test {d_test} (Res: {res:.1e})')
            print(f"Scenario n={n}, d_v={d_v} -> Grado test {d_test}: Residuo = {res:.2e}")
        
        plt.title(f"Test n={n}, d_vero={d_v}")
        plt.xlabel("Variabile Indipendente"); plt.ylabel("Valore Osservato (Target)")
        plt.legend(); plt.grid(True); plt.show()

def run_exercise_2():
    print("\n" + "="*60 + "\nESERCIZIO 2: DATASET SALARY\n" + "="*60)
    csv_path = os.path.join(BASE_DIR, "Salary_dataset.csv")
    df = pd.read_csv(csv_path)
    x, y = df['YearsExperience'].values, df['Salary'].values
    x_norm = (x - x.min()) / (x.max() - x.min())
    
    plt.figure(figsize=(10, 6))
    plt.scatter(x_norm, y, label="Dati reali", color='blue', alpha=0.6)
    x_plot = np.linspace(0, 1, 100)
    
    for d in [1, 3, 5]:
        alpha, res = risolvi_svd(x_norm, y, d)
        print(f"Grado {d}: Residuo = {res:.2e}")
        y_plot = np.polyval(alpha[::-1], x_plot)
        plt.plot(x_plot, y_plot, label=f"Grado {d}")
        
    plt.title("Regressione Polinomiale - Salary Dataset")
    plt.xlabel("Anni Esperienza (Normalizzati)"); plt.ylabel("Stipendio")
    plt.legend(); plt.grid(True); plt.show()

def run_exercise_3():
    print("\n" + "="*60 + "\nESERCIZIO 3: BIKE SHARING (FEATURE IMPORTANCE)\n" + "="*60)
    csv_path = os.path.join(BASE_DIR, "day.csv")
    data = pd.read_csv(csv_path)
    features = ["temp", "hum", "windspeed", "atemp"]
    X_raw = data[features].values
    y = data["cnt"].values
    X = (X_raw - X_raw.min(axis=0)) / (X_raw.max(axis=0) - X_raw.min(axis=0))
    
    model = LinearRegression().fit(X, y)
    r2_full = r2_score(y, model.predict(X))
    print(f"R² Modello Completo: {r2_full:.4f}")
    
    importance = []
    for i in range(len(features)):
        X_rem = np.delete(X, i, axis=1)
        m_rem = LinearRegression().fit(X_rem, y)
        r2_rem = r2_score(y, m_rem.predict(X_rem))
        importance.append(r2_full - r2_rem)
        print(f"Feature: {features[i]:10s} | Calo R²: {importance[-1]:.4f}")
        
    plt.figure(figsize=(10, 6))
    plt.bar(features, importance, color='teal')
    plt.xlabel("Feature rimosse"); plt.ylabel("Calo R² (Importanza)")
    plt.title("Feature Importance - Bike Sharing"); plt.show()

if __name__ == "__main__":
    run_exercise_1()
    run_exercise_2()
    run_exercise_3()