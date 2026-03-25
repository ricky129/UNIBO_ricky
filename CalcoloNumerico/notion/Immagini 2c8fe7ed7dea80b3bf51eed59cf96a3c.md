# Immagini

Date: December 13, 2025
Created by: Riccardo Marchesini
Last updated time: December 14, 2025 4:34 PM

# Dalle Immagini Digitali al Filtraggio

Quando un’immagine viene convertita da analogica a digitale, la continuità dei dati catturati dal sensore viene discretizzata in unità fondamentali chiamate pixel, tramite il processo di **campionamento e digitalizzazione**. Informaticamente, un'immagine non è altro che una **matrice numerica** di dimensioni $M×N$, dove i coefficienti rappresentano l'intensità del colore in una specifica posizione $(x,y)$.

La struttura di questa matrice dipende dal tipo di immagine:

- **Scala di grigi:** ogni cella della matrice contiene un valore intero (solitamente 8 bit, da 0 a 255), dove 0 rappresenta il nero e 255 il bianco;
- **Colori (RGB):** l'immagine è ottenuta dalla sovrapposizione di tre matrici (dette canali), corrispondenti alle intensità di Rosso, Verde e Blu. Ogni pixel è quindi descritto da un vettore di tre valori.

Poiché le immagini sono, di fatto, insiemi di numeri, è possibile applicare operazioni matematiche per elaborarle, e.g., sfocare, rilevare bordi, rendere più nitida. L'operazione fondamentale per questo tipo di elaborazione è la **convoluzione**.

## Il Processo di convoluzione

In matematica, la convoluzione è un’operazione matematica che combina due funzioni per produrne una terza, la quale esprime come la forma di una viene modificata dall'altra.

Nel dominio continuo, essa è definita dall'integrale:

$$
(f∗g)(t)=∫^{−∞}_∞f(τ)g(t−τ)dτ
$$

Tuttavia, nel contesto dell'**imaging digitale**, il quale ha dominio discreto, le funzioni sono le matrici descritte in precedenza. Definiamo quindi:

- $f(x,y)$: l'immagine originale (la matrice di input);
- $g(x,y)$: una matrice molto più piccola, detta **Kernel** (o nucleo di convoluzione), che agisce come filtro: ce ne sono di predefinite in base all’operazione che si vuole fare, e.g., kernel gaussiano per la sfocatura.

La convoluzione discreta 2D si traduce nella somma pesata dei pixel vicini e viene calcolata come

$$
(f∗g)(x,y)=∑^{M−1}_{i=0}∑^{N−1}_{j=0}f(i,j)⋅g(x−i,y−j)
$$

Operativamente, questo processo di filtraggio avviene tramite un meccanismo a "finestra scorrevole":

- Si sovrappone il **Kernel** (solitamente una matrice n×n con n dispari) a una porzione dell'immagine, facendo coincidere il centro del Kernel con il pixel di interesse;
- Si moltiplicano i valori del Kernel per i valori dei pixel sottostanti dell'immagine originale;
- Si sommano tutti i prodotti ottenuti per generare un unico nuovo valore, che diventerà il nuovo valore del pixel nell'immagine processata;
- Si ripete l'operazione spostando il Kernel su ogni pixel dell'immagine.

![image.png](Immagini/image.png)

# Esempio pratico

Assumiamo che la seguente immagine sia la nostra matrice $A$:

![image.png](Immagini/image%201.png)

E supponiamo che la seguente matrice sia il nostro nucleo di convoluzione $K$:

![image.png](Immagini/image%202.png)

Vogliamo estendere l’immagine, ovvero aggiungere contenuto a destra, sinistra, sopra e sotto. 
La matrice $A$ ha dimensioni $503 \times 503$  e $K$ ha dimensioni $3 \times 3$, quindi possiamo ottenere un’estensione di $A$ di dimensioni $503 + (3 − 1) × (503 + (3 − 1)=505 \times 505$. Questo risulta in una minima estensione dell’immagine, quasi impercettibile. Se avessimo più pixel, potremmo ottenere dei risultati più concreti, e in base all’algoritmo scelto otterre vari risultati detti **condizioni di bordo**:

![image.png](Immagini/image%203.png)

I calcoli da effettuare sono dunque i seguenti:

![image.png](Immagini/image%204.png)

Se uso un kernel i cui coefficienti hanno somma 0, sappiamo che se un pixel ha approssimativametne lo stesso colore dei quattro che gli sono adiacenti, allora verrà rimpiazzato da un valore approssimato a zero, quindi di colore nero. Ne segue che tutti e soli i pixel che avranno un valore $\neq 0$ saranno quelli posizionati in mezzo a due regioni di colori contrastanti. Pertanto, questo è un filtro che evidenzia i bordi dell’immagine:

![image.png](Immagini/image%205.png)

## Formalizzazione Matematica e Linearità

Per gestire rigorosamente l'estensione dell'immagine (i bordi), introduciamo il concetto di **Pattern di estensione** $\mathcal{P}$. La convoluzione vincolata a questo pattern si scrive:

$$
[K∗(⋅)∣\mathcal{P}]
$$

In pratica, questa formula dice: "Stiamo calcolando la convoluzione di $(⋅)$ usando $K$, ma specificando esplicitamente quale regola $\mathcal{P}$ usiamo per inventare i pixel mancanti ai bordi (es. aggiungere zeri, ripetere l'ultimo pixel, ecc.)".

È fondamentale notare che **per delle opportune scelte del pattern di estensione $\mathcal{P}$**, l'operazione mantiene la proprietà di linearità. Questo ci permette di riscrivere l'intera operazione di convoluzione non più come uno scorrimento, ma come un prodotto matriciale algebrico.
Esiste infatti un'**unica** matrice $T$ di dimensioni $(N⋅M)×(N⋅M)$ tale che:

$$
TL(X)=L([K∗X∣\mathcal{P}])
$$

- $\mathcal{L}(X)$ : Indica la **Linearizzazione** (o *Flattening*) dell'immagine. Immagina di prendere le righe della tua matrice immagine $X$ e metterle una dopo l'altra per formare un lunghissimo vettore colonna;
- $T$: Esiste un'**unica** matrice $T$ (spesso chiamata *Matrice di Toeplitz* a blocchi) che contiene tutti i valori del Kernel $K$ disposti in modo strategico.

La formula dice che: "Applicare la convoluzione 2D con scorrimento è matematicamente identico a moltiplicare questo lunghissimo vettore immagine per la grande matrice $T$". Questo passaggio è cruciale per **ottimizzare i calcoli** nei computer.

# Sistemi di formazione dell’immagine

Supponiamo di voler fotografare una singola fonte luminosa puntiforme, per esempio una stella, ed osserviamo cosa succede nella conversione da analogico a digitale senza convoluzione.

![image.png](Immagini/image%206.png)

Anziché avere un’immagine con piccolo gruppo di pixel chiari circondati tutti pixel scuri, l’immagine è più simile ad una macchia centrata nel punto in cui avremmo dovuto vedere la nostra fonte luminosa puntiforme. Questo fenomeno di allargamento delle fonti luminose puntiformi è dato dai difetti della mia lente e della mia macchina e dalle proprietà fisiche della radiazione luminosa. Ogni macchina interpreterà questi tre fattori in modo diverso, ma sempre in modo **deterministico**. Quindi ogni sistema di cattura dell’immagine avrà associata una “funzione” di sfocatura, o **Point Spread Function (PSF)**, che sarà la stessa per tutte le fonti luminose: se io ho la stessa identica fonte luminosa in due punti diversi dell’immagine, otterrò la stessa macchia due volte. Allo stesso modo, diverse fonti luminose si tradurranno in delle macchie in modo proporzionale alle altre diverse fonti luminose nell’immagine. Questo è un vantaggio perché: **semplifica l'elaborazione:** Se la PSF è invariante, l'effetto totale sull'immagine intera è una semplice **convoluzione** tra l'oggetto originale e la PSF.

- È proprio questa proprietà che ci permette di scrivere l'operazione come
    
    $$
    (f∗g)(x,y)=∑_i∑_jf(i,j)⋅g(x−i,y−j)
    $$
    
- Senza l'invarianza, l'operazione diventerebbe molto più complessa (una correlazione non stazionaria).
- **Semplifica la Deconvoluzione:** Permette di usare algoritmi di deconvoluzione (per rimuovere la sfocatura e recuperare l'immagine originale) che sfruttano la Trasformata di Fourier, rendendo il processo molto più veloce e trattabile.

**In sintesi:** I sistemi ottici ideali sono progettati per essere spazi invarianti. Questa proprietà è la condizione necessaria affinché l'operazione di sfocatura possa essere modellata da una **convoluzione**, rendendo l'analisi e la correzione dell'immagine matematicamente trattabili.
Se $x$ è un’immagine che rappresenta perfettamente il nostro oggetto originale, $K$ è un qualche kernel di convoluzione e $\mathcal{P}$ è un pattern di estensione:

$$
PSF(x)=[K*x|\mathcal{P}]
$$

# Rumore

Fino a questo punto, sono state descritte fonti deterministiche di errore nella rappresentazione di oggetti. Chiaramente, queste non sono le sole. Infatti, nel corso dell'acquisizione dell'immagine fenomeni aleatori e sostanzialmente imprevedibili danneggiano ulteriormente la nitidezza dell'immagine ottenuta.
Definiamo ora un immagine (vettore) $w$ i cui valori dei pixel siano stati selezionati aleatoriamente, secondo la distribuzione del **rumore Gaussiano bianco**. Possiamo quindi fornire un modello matematico discreto che descriva l'immagine sfuocata e rumorosa $y^δ$ (quella restituita dal nostro sistema di formazione di immagini), a partire dall’immagine ideale $x$:

$$
y^δ = PSF(x) + w = [K ∗ x | \mathcal{P}] + w
$$

Sfruttando la linearità della convoluzione discussa in precedenza, possiamo riscrivere questo modello in forma matriciale compatta:

$$
y^δ=Ax+w
$$

dove:

- $y^δ$: è l'immagine osservata (vettorizzata);
- $x$: è l'immagine originale sconosciuta (vettorizzata);
- $A$: è la matrice di convoluzione (spesso di Toeplitz a blocchi) che rappresenta la PSF;
- $w$: è il vettore del rumore additivo.

Alternativamente, nel dominio delle frequenze o usando la notazione operatoriale, il modello è equivalente a:

$$
\mathcal{L}(F) = T \mathcal{L}(f) + \mathcal{L}(w)
$$

![image.png](Immagini/image%207.png)

![image.png](Immagini/image%208.png)

## Codice

```python
# CRAZIONE di un PROBLEMA TEST
from ProblemiInversi import operators, solvers, utilities
import numpy as np
import matplotlib.pyplot as plt
from skimage import data
# Lettura dei dati da skimage
x = data.camera()
nx, ny = x.shape
# Normalizzazione (nel range [0, 1])
x = x / x.max()
plt.imshow(x, cmap="gray")
plt.title("Originale")
plt.axis("off")
plt.show()
# Definizione kernel di blur e operatore associato
kernel = utilities.gaussian2d_kernel(k=11, sigma=3)
A = operators.ConvolutionOperator(kernel)
# Visualizzazione kernel di blur (PSF)
plt.imshow(kernel, cmap='hot')
plt.axis('off')
plt.show()
# Sfocatura dell'immagine e aggiunta di rumore
y = A(x)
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
```

## Il problema inverso

Per recuperare l’immagine originale $x$ avendo a disposizione solo il dato corrotto $y^δ$ e la conoscenza del sistema A, dovremmo invertire la relazione $y^δ=Ax$. Tuttavia questo approccio diretto è impossibile per due motivi:

- il **rumore $w$:** non esiste una $x|Ax=y^δ$, poiché $y^δ$ contiene una componente casuale;
- il **malcondizionamento:** la matrice sfocata $A$ tende ad attenuare le alte frequenze. La sua inversa $A^{-1}$ o pseudo-inversa tenderebbe quindi ad amplificare enormemente le piccoe variazioni dovute al rumore $w$.

# Soluzione naive

Poiché non possiamo trovare una soluzione esatta, cerchiamo la "miglior soluzione approssimata". La **soluzione naive** è quella che cerca di fidarsi ciecamente dei dati misurati, minimizzando la discrepanza tra il modello e l'osservazione.

Matematicamente, questo corrisponde a risolvere il problema dei **minimi quadrati**:

$$
x_{naive}=\min_x ||Ax-y^δ||^2_2
$$

![image.png](Immagini/image%209.png)

![image.png](Immagini/image%2010.png)

Questa formulazione cerca l'immagine $x$ che, se fosse stata acquisita dal sistema $A$, avrebbe prodotto un risultato il più simile possibile a $y^δ$.

Dal punto di vista computazionale, calcolare la soluzione tramite la SVD (Decomposizione ai Valori Singolari) (di solito usata per risolvere il problema dei minimi quadrati lineari) è spesso proibitivo per immagini reali, dato che la complessità è $O(\frac34mn^2)$. Si preferisce quindi passare alle **equazioni normali**:

$$
A^TAx=Ty^δ
$$

Poiché la matrice $A^TA$ è simmetrica e definita positiva (assumendo $A$ di rango massimo), è conveniente utilizzare metodi iterativi per risolvere il sistema senza dover invertire matrici enormi. L'algoritmo scelto è solitamente il **CGLS** (Conjugate Gradient Least Squares) applicato alle equazioni normali.

Tuttavia, come evidenziato dalle immagini di esempio, questa soluzione viene detta "naive" perché, ignorando il malcondizionamento di A, **tende ad amplificare il rumore**, producendo un'immagine ricostruita spesso inutilizzabile e piena di "grana" o artefatti.

## Codice

```python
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
```