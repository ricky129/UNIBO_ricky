import numpy as np

# Definisci la funzione e la sua derivata
f = lambda x: x - np.cos(x)
df = lambda x: 1 + np.sin(x)

def newton(f, df, x0, tol1, tol2, maxit):
    k = 0
    x_new = x0

    while np.abs(f(x_new)) > tol1 and k <= maxit:
        # Verifica se la derivata è nulla per evitare divisioni per zero
        if df(x_new) == 0:
            raise ValueError("La derivata è nulla in x = {}. Il metodo di Newton non può procedere.".format(x_new))

        x_new = x0 - f(x0) / df(x0)
        if np.abs(x0 - x_new) < tol2:
            break
        x0 = x_new
        k += 1

    # Verifica la mancata convergenza
    if k > maxit:
        print("Attenzione: numero massimo di iterazioni raggiunto. La soluzione potrebbe non essere convergente.")

    return (x_new, k)

# Valore iniziale
x0 = 0
# Esegui il metodo di Newton
sol = newton(f, df, x0, 1.e-6, 1.e-5, 100)
# Visualizza i risultati
print(f"La soluzione di Newton: {sol[0]}")
print(f"Numero di iterazioni: {sol[1]}")
