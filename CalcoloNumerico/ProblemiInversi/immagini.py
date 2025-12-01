# CRAZIONE di un PROBLEMA TEST
import matplotlib.pyplot as plt
import numpy as np
from skimage import data

from ProblemiInversi import operators, solvers, utilities

# Lettura dei dati da skimage
x = data.camera()
"""
ottengo la matrice nx, ovvero il numero di righe e colonne
dell'immagine e ny il numero di pixel
"""
nx, ny = x.shape
# Normalizzazione (nel range [0, 1])
x = x / x.max()
# mostro l'immagine con relativa mappa di colori
plt.imshow(x, cmap="gray")
plt.title("Originale")
plt.axis("off")
plt.show()
# Definizione kernel di blur e operatore associato
kernel = utilities.gaussian2d_kernel(k=11, sigma=3)
"""
il ruolo della convoluzione nel modello è il ruolo di Ax.
A non mi dà già la convoluzione, ma l'operatore che dovrò
applicare a x
"""
A = operators.ConvolutionOperator(kernel)
# Visualizzazione kernel di blur (PSF)
plt.imshow(kernel, cmap='hot')
plt.axis('off')
plt.show()
# Sfocatura dell'immagine
y = A(x)
# Aggiunta di rumore
y_delta = y + utilities.gaussian_noise(y, noise_level=0.05)
# Visualizzazione problema test
plt.figure(figsize=(8, 4))
plt.subplot(1, 2, 1)
plt.imshow(x, cmap="gray")
plt.title("Originale")
plt.axis("off")
plt.subplot(1, 2, 2)
plt.imshow(y_delta, cmap="gray")
plt.axis("off")
plt.title("Corrotta")
plt.show()
#Calcolo della soluzione NAIVE come soluzione del problema dei minimi quadrat
# con le equazioni normali
# CGLS
cgls_solver = solvers.CGLS(A)
# Scelta di x0, kmax, atolf, tolx
x0 = np.zeros_like(x)
kmax = 30
tolf = 1e-8
tolx = 1e-8
# Soluzione
x_cgls = cgls_solver.solve(y_delta, x0, kmax, tolf, tolx)
# Visualizzazione ricostruzione
plt.figure(figsize=(10, 4))
plt.subplot(1, 3, 1)
plt.imshow(x, cmap="gray")
plt.title("Originale")
plt.axis("off")
plt.subplot(1, 3, 2)
plt.imshow(y_delta, cmap="gray")
plt.axis("off")
plt.title("Corrotta")
plt.subplot(1, 3, 3)
plt.imshow(x_cgls, cmap="gray")
plt.axis("off")
plt.title("Ricostruzione")
plt.show()
"""
A è una matrice mal-condizionata, quindi molto sensibile
al rumore. In questo caso, la soluzione ottenuta è molto
distorta dal rumore presente nella corrotta immagine. Il
codice aggiunge del rumore per simulare, ma questo rumore è
reale per via della digitalizzazione, e la soluzione
può essere molto distante.
La prima immagine è ottenuta con y = k*x, dove * è la
convoluzione. La seconda immagine è ottenuta con y = k*x + n,
dove n è un rumore gaussiano. La terza immagine è ottenuta
ricostruita e sarà più dettagliata della seconda.
Il numero di operazioni cambia perché i metodi iterativi
funzionano anche per migliorare la soluzione, ma richiedono
un numero maggiore di operazioni. In questo caso, il numero
di operazioni è maggiore perché il metodo CGLS richiede più
iterazioni per convergere. C'è un punto di diminishing
returns perché se aumento troppo le iterazioni, il rumore
diventa più evidente e la ricostruzione diventa meno precisa,
perché aumenta alla varianza della soluzione. In generale,
questo capita nei problemi inversi quando la matrice è mal
condizionata e il rumore è presente nella corrotta immagine.
Il condizionamento è legato alla matrice originale, quindi
mi serve una matrice simile a quella che sto usando per
questo test, ma regolarizzata per renderla ben-condizionata.
La regolarizzazione agisce sulla funzione da minimizzare,
non direttamente sulla matrice. Fin'ora ho risolto un
problema di minimi quadrati min_x||Ax-b||. Si aggiunge un
termine \lambda > 0(parametro di regolarizzazione) e una
funzione di regolarizzazione R (prior):
min_x||Ax-b|| + \lambda*R(x) . Ora è un classico problema
di minimizzazione, non strettamente più di minimi quadrati.
R si può implementare in diversi modi ma ne vedremo solo una.
Mi impone una certa regolarità sulla soluzione dell'
immagine. (R è una delle funzioni da minimizzare nel primo
homework). \lamdba è un peso, un trade off tra Ax e y^\delta.
R mi dice che devo trovare una x che minimizza la funzione
prior, perché si calcola come R(x). Spesso \lambda viene
scelto in modo euristico. Nel nostro caso scelgo come \lambda
||x||^2 _2. Scegliendo \lambda troppo piccolo avrò un grafico
piatto, di energia minima. Posso riscrivere
min_x ||Ax-y||_2 + \lambda*||x||^2 _2 (Regolarizzazione di
Thikonov) in A^T + y^\sigma.
Il condizionamento di A varia in base a quanto sono distanti
l'auto valore massimo e minimo di A^T. Con questo
procedimento ho ??? per avere autovalori più vicini.
"""
#Calcolo metrice di errore
print('ER',utilities.rel_err(x_cgls,x))
print('PSNR',utilities.psnr(x_cgls,x))
print('SSIM',utilities.ssim(x_cgls,x))
