[[UNIBO_ricky/secondo_anno/CalcoloNumerico/Appunti/Calcolo numerico|← Calcolo Numerico]]

Date: December 12, 2025
Created by: Riccardo Marchesini
Last updated time: December 15, 2025 4:47 PM

# Introduzione

Assegnate $n$ coppie di dati, $(x_i, y_i), i = 1, …, n$, un modello predittivo è una funzione $f(x)$ dipendente da due o più parametri $\theta = (\theta_1, …, \theta_k)$ che “rappresenta” i dati. In particolare, $x$ è una **variabile indipendente** e $y$ una **variabile dipendente** e la funzione $f$ deve rappresentare il modello che descrive la relazione fra $x$ e $y$. Assegnato quindi un valore $\tilde{x} \in [min(x_i), max(x_i)]$, il modello deve predire un valore $\tilde{y} = f(\tilde{x})$ coerente con i dati assegnati.

---

# Addestramento

All’atto pratico, il modello ha un set di dati, e.g., la metratura di certe case e il loro prezzo. Durante l’addestramento prende la metratura di ogni casa, fa una supposizione del suo costo (la prima sarà totalmente a caso) e controlla di quanto ha sbagliato, ovvero la **funzione di costo** o Loss function. 

## Funzione di costo

Definita quindi la loss function:

$$
\mathcal L(\theta)=\sum^n_{i=1} h(f(x_i,\theta), y_i)
$$

Dove $h$ è il costo o errore su un singolo parametro o peso.

Il problema diventa calcolare i parametri $θ$ che minimizzano l'errore totale:

$$
\arg\min\limits_{\theta\in \real ^k}\mathcal L(\theta)
$$

Il modello aggiusta il suo giudizio su “quanto pensa” che 1$m^2$ possa costare in base alla dimensione dell’errore. Per ogni previsione sbagliata il modello (che sa la soluzione dal dataset) calcola il gradiente delle derivate parziali dei suoi pesi rispetto all’errore.

# Regressione

## Scelta della funzione $h$: l’errore quadratico medio MSE

Quando l’obiettivo del modello $f$ è predire un valore continuo (come un prezzo o una metratura), si parla di **problema di regressione**.

Nel contesto della **regressione polinomiale**, la funzione di costo più comunemente utilizzata è l’**errore qudratico**, che quantifica la discrepanza tra il valore predetto $f(x_i,\theta)$ e il valore reale $y_i$ elevandola al quadrato.

La funzione di perdita $h$ per il singolo campione è:

$$
h(f(x_i, \theta),y_i)=(f(x_i,\theta)-y_i)^2
$$

Quindi la funzione di perdita totale è:

$$
\mathcal L(\theta)=\sum^n_{i=1} (f(x_i,\theta)- y_i)^2
$$

Dove $\theta$ è il vettore dei coefficienti del polinomio.

## Regressione lineare e quadratica

Nel caso della **regressione lineare** il polinomio è una **retta**:

$$
f(x,\theta)=\theta_0+\theta_ix
$$

Nel caso della **regressione quadratica** il polinomio è una parabola:

$$
f(x,\theta)=\theta_0+\theta_1x+\theta_2x^2
$$

## Generalizzazione

In generale il polinomio di grado $k$ dipende da $k+1$ parametri:

$$
f(x,\theta)=\theta_0+\theta_1x+
\theta_2x^2+...+\theta_kx^k
$$

Quindi la funzione di perdita di una regressione polinomiale ha la seguente forma:

$$
\mathcal{L}(\theta) = \sum_{i=1}^{n} (\theta_0 + \theta_1 x_i + \theta_2 x_i^2 + \dots + \theta_k x_i^k - y_i)^2
$$

Con le seguenti notazioni: $\theta = (\theta_0, \theta_1, \theta_2, \dots, \theta_k)^T, y = (y_1, y_2, \dots, y_n)^T$ e matrice $n \times (k+1)$:

$$
\Phi = \begin{pmatrix}
x_1^0 & x_1^1 & x_1^2 & \dots & x_1^k \\
x_2^0 & x_2^1 & x_2^2 & \dots & x_2^k \\
... \\
x_n^0 & x_n^1 & x_n^2 & \dots & x_n^k
\end{pmatrix}
$$

Possiamo riscrivere la funzione di perdita:

$$
\mathcal{L}(\theta) = ||\Phi \theta - y||_2^2
$$

e quindi i parametri $\theta$ si ottengono risolvendo il problema di minimo:

$$
\arg\min_{\theta \in \real^k} ||\Phi \theta - y||_2^2
$$

che è detto **Problema dei minimi quadrati lineare**.

## Esempio pratico

- **Dati reali**:
    - $x_1 = 100$;
    - $x_2=3$;
    - $R \text{ (oppure y)}= €305 000$.
- **Pesi attuali**:
    - $w_1 = 2500$;
    - $w_2 =10 000$.
1. **Previsione** (inferenza): $P = (w_ix_i)+(w_2x_2)P=€280,000$
2. calcolo del **Costo**: $\mathcal{L} = (R-P)^2=625M$
3. calcolo del **gradiente**: Il modello deve calcolare la “colpa” di $w_1$ e $w_2$ sull’errore appena fatto:
    
    $$
    \nabla \mathcal{L} = [\frac{\partial f}{\partial w_1}, \frac{\partial f}{\partial w_2}]=[-5M, -150,000]
    $$
    
4. aggiornamento dei pesi
    1. $w_{1nuovo} = w_{1vecchio}-\eta(\frac{\partial f}{\partial w_1})=2500.005$
    2. $w_{2nuovo} = w_{2vecchio}-\eta(\frac{\partial f}{\partial w_2})=10,000.00015$

Ripetendo questo processo milioni di volte i pesi convergeranno verso valori che minimizzano l’errore medio.

---

# Scelta del learning rate $\eta$

La scelta del learning rate è essenziale per aumentare l’efficienza dell’addrestramento. L’idea generale è di usare un passo più grande all’inizio e diminuirlo man mano che ci si avvicina al minimo.

- **Step decay**: riduci $\eta$ di un fattore 10 per ogni $X$ epoche. Semplice ma impreciso.
- **Exponential decay**: $0< \gamma < 1$ è il **decay rate** e viene aumentato ad ogni epoca. Meno impreciso dello step decay ma dipende troppo da $\gamma$ e rischia la divergenza.
    
    $$
    \eta_k = \eta_0 \gamma^k
    $$
    
- **Time-based decay**:
    
    $$
    \eta_k=\frac{\eta_0}{1+ck}
    $$
    
    Puoi vedere questa formula come il prodotto di due componenti:
    
    1. $η_0$ **(Costante di Scaling):** Il tasso di apprendimento iniziale. È un valore fisso che determina l'altezza di partenza.
    2. $1+ck_1$ **(Fattore di Decadimento):** Questo è il **fattore moltiplicativo** che, ad ogni passo k, riduce il valore iniziale. Questo fattore determina la **forma** e la **velocità** con cui la curva scende.
    
    Lento e sicuro, ma la curva $\frac{1}{1+ck}$ potrebbe scendere troppo lentamente dopo la fase iniziale. Questo significa che, dopo molte iterazioni, il tasso di apprendimento potrebbe rimanere "bloccato" a un valore ancora troppo alto, rendendo difficile affinare la soluzione nell'intorno del minimo.
    
    Il parametro $c$ è un iperparametro che deve essere scelto tramite *trial and error* o *tuning*. Non esiste una regola universale per determinarlo. È molto difficile da decidere con precisione in quanto completamente arbitrario. È sensibile al batch-size in quanto la formula si base sul numero di iterazioni $k$, ovvero il numero di mini-batch elaborati. Se il *batch-size* raddoppia, il numero di iterazioni $k$ per completare un'epoca si dimezza. Per ottenere lo stesso tasso di decadimento in termini di **epoche**, potresti dover aggiustare il parametro $c$. Questo rende il *decay rate* meno indipendente dalla configurazione hardware/di addestramento rispetto ad altri schemi che si basano direttamente sul numero di epoche completate.
    
    <aside>
    💡
    
    Un **iperparametro** è una variabile di configurazione esterna che viene impostata **manualmente** dal data scientist o dall'ingegnere del machine learning, prima che il processo di addestramento del modello abbia inizio.
    
    In termini più semplici, gli iperparametri sono le "manopole di controllo" che definiscono l'architettura del modello e il modo in cui l'algoritmo apprenderà.
    
    </aside>

## File di codice sorgente collegati

> [!example] Implementazioni ed esercizi di codice
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/Homeworks/3/3.py|Homeworks/3/3.py]] — Script homework 3: analisi dati, modelli predittivi e regressione
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/Homeworks/3/analisidati.ipynb|Homeworks/3/analisidati.ipynb]] — Notebook Jupyter homework 3: fitting polinomiale e modelli di regressione
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/codiceProf/ipynb/modelli_approssimazione.ipynb|codiceProf/ipynb/modelli_approssimazione.ipynb]] — Notebook docente: modelli di approssimazione
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/codiceProf/ipynb/regressione_multipla_csv.ipynb|codiceProf/ipynb/regressione_multipla_csv.ipynb]] — Notebook docente: regressione lineare multipla da file CSV
> - [[UNIBO_ricky/secondo_anno/CalcoloNumerico/codiceProf/ipynb/sistemi_lineari.ipynb|codiceProf/ipynb/sistemi_lineari.ipynb]] — Notebook docente: risoluzione di sistemi lineari e condizionamento