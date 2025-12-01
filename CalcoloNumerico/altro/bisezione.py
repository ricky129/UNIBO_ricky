import sys

import numpy as np

# Aggiunge la directory contenente matplotlib_intro.py al
# percorso di Python
# Si assume che bisezione.py si trovi in
# CalcoloNumerico/Homeworks/1/
# e matplotlib_intro.py in CalcoloNumerico/Homeworks/
sys.path.append('..')
from matplotlib_intro import plot_mathematical_function


def f(x):
    return np.log(x + 1) - x

a = -0.1
b = 0.1

# Rappresenta la funzione utilizzando la utility modulare
plot_mathematical_function(
    func=f,
    a=a,
    b=b,
    title='Un grafico di f(x) = log(x+1) - x',
    xlabel='x',
    ylabel='y = f(x)'
)

N=10

def bisezione(f,a,b,N):
    # Inizializza c prima del ciclo per assicurarsi che sia
    # sempre definito,
    # specialmente se N (numero di iterazioni) è 0.
    c = a + (b - a) / 2
    for i in range (N):
        c=a+(b-a)/2 # Inizializza c
        if f(a)*f(c) < 0:
            b=c # intervallo di destra
        else:
          # sostituisco al posto del primo estremo, il
          # punto medio (intervallo di sinistra)
            a=c
    return c

c=bisezione(f,a,b,N)
print(f"zero calcolato {c}")
