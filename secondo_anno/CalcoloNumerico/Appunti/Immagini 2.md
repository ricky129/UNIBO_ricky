[[UNIBO_ricky/secondo_anno/CalcoloNumerico/Appunti/Calcolo numerico|← Calcolo Numerico]]

Date: December 14, 2025
Created by: Riccardo Marchesini
Last updated time: February 8, 2026 2:33 PM

# **Regolarizzazione di Tikhonov**

L'approccio naive tende ad amplificare enormemente il rumore presente nei dati misurati $y^δ$ a causa del **mal condizionamento** della matrice di convoluzione $A$. La **Regolarizzazione di Tikhonov** ti aiuta introducendo un termine aggiuntivo nel problema di minimizzazione. 

Iniziamo considerando la funzione di regolarizzazione di Tikhonov:

$$
\min_x f(x)= \min_x||Ax-y^{\delta}||_2^2 + \lambda ||x||_2^2
$$

dove:

- $∣∣Ax−y^δ∣∣^2_2$: è il **termine di discrepanza (o di dati)**. Misura quanto l'immagine ricostruita $x$, quando sfuocata da $A$, si avvicini ai dati corrotti osservati $y^δ$;
- $\lambda$: è il **parametro di regolarizzazione**. È un coefficiente positivo cruciale che bilancia l'importanza tra la fedeltà ai dati (primo termine) e la regolarità della soluzione (secondo termine).

La Regolarizzazione di Tikhonov offre i seguenti benefici:

- **Stabilizzazione del Problema:** il termine di regolarizzazione aggiunge "energia" alla matrice del sistema, trasformando il problema mal condizionato in uno ben condizionato, mitigando l'amplificazione del rumore;
- **Migliore Qualità Visiva:** penalizzando le variazioni eccessive (rumore), la soluzione di Tikhonov produce immagini ricostruite molto più lisce e visivamente meno affette da "grana" o artefatti rispetto alla soluzione naive;
- La soluzione è data esplicitamente da un sistema di equazioni lineari che è ben condizionato:
    
    $$
    	(A^TA+ \lambda I)x=A^Ty^{\delta}
    $$
    

Questo sistema lineare ha matrice ancora simmetrica e definita positiva quindi posso risolverlo applicando il metodo CGLS.

## Codice e risultati con $\lambda = 0.001$

```python
lmbda = 0.001

# Costruzione operatore di Tikhonov
M = operators.TikhonovOperator(A, L, lmbda)

# Solver CGLS + Tikhonov
cgls_tik_solver = solvers.CGLS(M)

# Soluzione
x_tik = cgls_tik_solver.solve(ybar_delta, x0, kmax, tolf, tolx)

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
plt.imshow(x_tik, cmap="gray")
plt.axis("off")
plt.title("Ricostruzione")
plt.show()

#Calcolo metriche di errore
print('ER',utilities.rel_err(x_tik,x))
print('PSNR',utilities.psnr(x_tik,x))
print('SSIM',utilities.ssim(x_tik,x))
```

![image.png](Immagini%202/image.png)

## Codice e risultati con $\lambda=0.1$

```python
# CREAZIONE di un PROBLEMA TEST

from ProblemiInversi import operators, solvers, utilities
import numpy as np
import matplotlib.pyplot as plt

from skimage import data

# Lettura dei dati da skimage
x = data.camera()

# Lettura dati da file immagine
#x=plt.imread("Baboon.bmp")

nx, ny = x.shape

# Normalizzazione (nel range [0, 1])
x = x / x.max()

# Definizione kernel di blur e operatore associato
kernel = utilities.gaussian2d_kernel(k=11, sigma=3.5)
A = operators.ConvolutionOperator(kernel)

# Sfocatura dell'immagine e aggiunta di rumore
y = A(x)
y_delta = y + utilities.gaussian_noise(y, noise_level=0.05)
# Calcolo soluzione regolarizzata con il metodo di Tikhonov e lambda fissato
# Problema di minimo risolto con CGLS

# Scelta parametri Tikhonov (L e lambda)
L = operators.Identity()
lmbda = 0.1

# Costruzione operatore di Tikhonov
M = operators.TikhonovOperator(A, L, lmbda)

# Definizione dati estesi ybar e ybar_delta
ybar = np.pad(y, ((0, 512), (0, 0)))
ybar_delta = np.pad(y_delta, ((0, 512), (0, 0)))

# Solver CGLS + Tikhonov
cgls_tik_solver = solvers.CGLS(M)

# Scelta di x0, kmax, tolf, tolx
x0 = np.zeros_like(x)
kmax = 100
tolf = 1e-8
tolx = 1e-8

# Soluzione
x_tik = cgls_tik_solver.solve(ybar_delta, x0, kmax, tolf, tolx)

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
plt.imshow(x_tik, cmap="gray")
plt.axis("off")
plt.title("Ricostruzione")
plt.show()

#Calcolo metriche di errore
print('ER',utilities.rel_err(x_tik,x))
print('PSNR',utilities.psnr(x_tik,x))
print('SSIM',utilities.ssim(x_tik,x))
```

![image.png](Immagini%202/image%201.png)

## Codice e risultati con $\lambda=1$

```python
lmbda = 1

# Costruzione operatore di Tikhonov
M = operators.TikhonovOperator(A, L, lmbda)

# Solver CGLS + Tikhonov
cgls_tik_solver = solvers.CGLS(M)

# Soluzione
x_tik = cgls_tik_solver.solve(ybar_delta, x0, kmax, tolf, tolx)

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
plt.imshow(x_tik, cmap="gray")
plt.axis("off")
plt.title("Ricostruzione")
plt.show()

#Calcolo metrice di errore
print('ER',utilities.rel_err(x_tik,x))
print('PSNR',utilities.psnr(x_tik,x))
print('SSIM',utilities.ssim(x_tik,x))
```

![image.png](Immagini%202/image%202.png)

# Come scegliere $\lambda$?

Come abbiamo visto dal nostro test, un parametro troppo piccolo non toglie il rumore dalla soluzione, mentre un parametro troppo grande produce una soluzione troppo regolare, in cui non e' piu' presente il rumore ma le oscillazioni o i picchi che ci sono nella soluzione esatta vengono troppo ridotti.

Teoricamente il valore ottimale del parametro $\lambda_{opt}$ e' quello che minimizza:

$$
\lambda_{opt}=\min_{\lambda}||x_{\lambda}-x_{GT}||_2^2
$$

dove $x_\lambda$ e' la soluzione calcolata in corrispondenza di un certo $\lambda$ e $x_{GT}$ e' la soluzione esatta (o ***ground truth***). 

Non esiste un metodo sempre efficiente per scegliere il parametro di regolarizzazione. In pratica spesso si usa una tecnica euristica che consiste nel provare alcuni parametri e scegliere quello che produce la soluzione che ci sembra migliore (trial and test).

Ci sono poi tecniche proposte che spesso non sono computazionalmente efficienti perche' richiedono molte esecuzioni del problema con parametri differenti per sceglierne poi uno sulla base di una certa regola.

La tecnica più utilizzata in pratica è il **principio di massima discrepanza**.

## Principio di massima discrepanza

Si chiama così perché il metodo sceglie, ad ogni passo, il punto in cui la **differenza** (discrepanza) tra il valore reale della funzione e l'approssimazione attuale è **massima**. In pratica, si va a lavorare dove il modello sta sbagliando di più per correggere l'errore nel modo più efficiente possibile.

Supponendo di conoscere la norma del rumore $||\delta||_2$ possiamo considerare la seguente relazione:

$$
||Ax_{tik}-y^{\delta}\|_2=\nu_{DP}||\delta||_2
$$

dove (anche ripasso di alcuni termini da [Immagini 1](Immagini%201.md)):

- $y^\delta$: è il **vettore dei dati misurati**, che sono affetti dal rumore $\delta$;
- $x_{tik}$: è la **soluzione regolarizzata**, ovvero il vettore incognito che si sta cercando di stimare, ottenuta utilizzando il metodo di Thikonov con il parametro di regolarizzazione $\lambda_{DP}$;
- $A$: è la **matrice del sistema**, che descrive come la vera soluzione si relaziona idealmente con i dati perfetti $y$, cioè $Ax=y$;
- $Ax_{tik}-y^\delta$: è il **vettore delle differenze** tra i dati ricostruiti e i dati osservati;
- $||Ax_{tik}-y^{\delta}\|_2$ : è la **norma euclidea** $\ell_2$ del vettore delle differenze, ovvero una singola misura scalare di **quanto i dati ricostruiti differiscono dai dati misurati**, anche detto **errore residuo** o $R(\lambda)$.
- $\nu_{DP}$: è una **costante di scala** o **fattore di tolleranza** che agisce come un **moltiplicatore** per la norma del rumore, il suo scopo è definire il valore esatto a cui il residuo del modello $||Ax_{tik}-y^{\delta}\|_2$ deve eguagliare la discrepanza sui dati $\nu_{DP}||\delta||^2_2$ per selezionare il parametro di regolarizzazione $\lambda_{DP}$. Di solito viene scelto come un valore di poco superiore a 1.

## Ricerca di $\lambda$ e soluzione

Durante la ricerca di $\lambda_{DP}$ adatto, otterrò un residuo diverso per ogni valore. La ricerca si ferma quando $R(λ)$ è sufficientemente vicino al target $\nu_{DP}||\delta||^2_2$.

Durante la ricerca, $R(\lambda)$:

- **Varia con Continuità:** Significa che se tu cambi $λ$ di una piccola quantità, anche il residuo $R(λ)$ cambierà di una piccola quantità, **senza salti improvvisi** o interruzioni.
    - Matematicamente, la dipendenza della soluzione $x_λ$ e quindi del residuo $R(λ)$ dal parametro $λ$ è una funzione continua.
- **Varia in Modo Monotono:** Significa che all'aumentare o al diminuire di $λ$, il residuo $R(λ)$  si muove sempre e solo in una direzione (in questo caso, è **monotonamente crescente**):
    - **Se $λ→0$ (poca regolarizzazione):** La soluzione $x_λ$ si avvicina alla soluzione ai minimi quadrati dei dati rumorosi $y^δ$, dunque $∣∣Ax_λ−y^δ∥_2→0$ .
    - **Se $λ→∞$ (eccessiva regolarizzazione):** La soluzione $x_λ$ è fortemente vincolata e $Ax_λ$ si allontana dai dati osservati $y^δ$. Il residuo $R(λ)$ **aumenta** e tende a $||y^δ∥_2$.

In sintesi, mentre $λ$ varia da 0 a $∞$, il residuo  $R(λ)$  varia in modo fluido e prevedibile da 0 a $∣∣y^δ∥_2$.

### Collegamento tra Monotonia/Continuità e Unicità della Soluzione

La continuità e la monotonia della curva del residuo $R(λ)$ sono esattamente ciò che garantisce l'**esistenza e l'unicità** della soluzione $λ_{DP}$ che soddisfa il Principio di Massima Discrepanza.

- **La Funzione Obiettivo:** La funzione obiettivo è trovare $λ$ tale che $R(λ)=ν_{DP}∣∣δ∣∣^2_2$.
- **Target:** Il valore target $ν_{DP}∣∣δ∣∣^2_2$ è una costante positiva. Per la validità del metodo, deve essere soddisfatta la condizione che $0<ν_{DP}∣∣δ∣∣^2_2<∣∣y^δ∥_2$.
- **Garanzia di Esistenza e Unicità (Teorema dei Valori Intermedi):**
    - Poiché $R(λ)$ è **continuo** (vedi punto 1) e varia da 0 a $∣∣y^δ∥_2$ mentre $λ$ varia da 0 a ∞.
    - Poiché il valore target $ν_{DP}∣∣δ∣∣^2_2$ si trova strettamente tra il valore minimo e il valore massimo di $R(λ)$.
        - Questo garantisce, per il Teorema dei Valori Intermedi, $\exists λ|R(\lambda)=ν_{DP}$.
- **Garanzia di Unicità (Monotonia):**
    - Poiché $R(λ)$ è **monotonamente crescente** (aumentando $λ$, $R(λ)$  aumenta sempre), la funzione attraversa il valore target $ν_{DP}∣∣δ∣∣^2_2$ **una sola volta**.
    - Questo garantisce che il valore di $λ_{DP}$ che soddisfa la condizione sia **unico**.

<aside>
💡

Per verificare sperimentalmente il parametro "ottimale" nel caso in cui si abbia la soluzione esatta (cioè in un problema test) è quello di verificare quale parametro rispetto a quelli scelti produce l' errore minore rispetto alla "ground truth" $x_{GT}$, utilizzando per esempio l' errore relativo già definito in precedenza:

$$
ER = \frac{||x - x_{GT}||_2^2}{||x_{GT}||_2^2}
$$

</aside>

# Regolarizzazione con Variazione Totale

Una funzione di regolarizzazione alternativa a quella di Tikhonov e molto utilizzata nell'imaging è la funzione di Variazione Totale TV definita in questo modo:

$$
TV(x)=||\nabla(x)||_1=\sum_{i=1}^M\sum_{j=1}^n \sqrt{(x_{i+1,j}-x_{i,j})^2+(x_{i,j+1}-x_{i,j})^2}
$$

La funzione TV non è differenziabile nel punto (0,0). Per ottenere la differenziabilità, si inserice un piccolo parametro $\beta>0$:

$$
TV^{\beta}(x)=\sum_{i=1}^m\sum_{j=1}^n \sqrt{(x_{i+1,j}-x_{i,j})^2+(x_{i,j+1}-x_{i,j})^2+\beta^2}
$$

valori di solito utilizzati per $\beta$ sono dell' ordine di $10^{-3}$.

Il problema di regolarizzazione diventa quindi:

$$
min_x ||Ax-y^{\delta}||_2^2+\lambda TV^{\beta}(x)
$$

## Codice e risultati con $\lambda=1$

Questo problema di minimo di una funzione convessa puo essere risolto per esempio con il metodo di discesa del gradiente, utilizzando l'algoritmo di backtracking per la scelta del passo per garantirne la convergenza al punto di minimo.

```python
# Calcolo soluzione regolarizzata con Total Variation 
#  problema di minimo risolto con Discesa Gradiente

# Solver per Total Variation
gd_tv_solver = solvers.GDTotalVariation(A, beta=1e-3)

# Scelta parametri TV (beta e lambda)
beta = 1e-3
lmbda = 1

# Scelta di x0, kmax, tolf, tolx
x0 = np.zeros_like(x)
kmax = 30
tolf = 1e-8
tolx = 1e-8

# Soluzione
x_TV, obj_val, grad_norm = gd_tv_solver.solve(y_delta, lmbda, x0, kmax, tolf, tolx)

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
plt.imshow(x_TV, cmap="gray")
plt.axis("off")
plt.title("Ricostruzione")
plt.show()

#Calcolo metriche di errore
print('ER',utilities.rel_err(x_TV,x))
print('PSNR',utilities.psnr(x_TV,x))
print('SSIM',utilities.ssim(x_TV,x))
```

![image.png](Immagini%202/image%203.png)

## File di codice sorgente collegati

> [!example] Implementazioni ed esercizi di codice
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/Homeworks/4/4.py|Homeworks/4/4.py]] — Script homework 4: problemi inversi e deblurring/denoising di immagini
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/Homeworks/4/imaging.ipynb|Homeworks/4/imaging.ipynb]] — Notebook Jupyter homework 4: ricostruzione e filtri di immagini
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/Homeworks/4/ProblemiInversi/solvers.py|solvers.py]] — Algoritmi risolutori per problemi inversi di imaging
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/Homeworks/4/ProblemiInversi/operators.py|operators.py]] — Operatori lineari e matriciali di corruzione e blur
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/Homeworks/4/ProblemiInversi/utilities.py|utilities.py]] — Metriche di qualità (ER, PSNR, SSIM) e funzioni di utilità
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/Homeworks/4/ProblemiInversi/examples.py|examples.py]] — Esempi applicativi di ricostruzione immagini
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/codiceProf/ipynb/immagini.ipynb|codiceProf/ipynb/immagini.ipynb]] — Notebook docente parte 1: introduzione all'imaging e problemi inversi
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/codiceProf/ipynb/immagini2.ipynb|codiceProf/ipynb/immagini2.ipynb]] — Notebook docente parte 2: regolarizzazione e metodi iterativi
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/codiceProf/ipynb/CGLS.ipynb|codiceProf/ipynb/CGLS.ipynb]] — Notebook docente: metodo CGLS (Conjugate Gradient Least Squares)