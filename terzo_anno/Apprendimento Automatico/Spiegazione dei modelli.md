### 1. Cos'è formalmente un "Modello" in Machine Learning?

In informatica e matematica, l'apprendimento automatico affronta problemi di **approssimazione di funzioni**. Dato un insieme di esempi di addestramento (_training set_) composti da coppie input-output: \[\mathcal{D} = {(x^{(1)}, y^{(1)}), (x^{(2)}, y^{(2)}), \dots, (x^{(m)}, y^{(m)})\ swallow}\] dove \(x \in X\) è un vettore di attributi/feature e \(y \in Y\) è l'etichetta (discreta in classificazione, continua in regressione), l'obiettivo è stimare una funzione target sconosciuta \(f: X \to Y\) (o una probabilità condizionata \(P(Y|X)\)).

Un **modello** è l'infrastruttura formale che permette di **specificare e calcolare una funzione \(h\) all'interno di uno Spazio delle Ipotesi \(\mathcal{H}\)**.

Il modello è definito da:

1. **Spazio delle Ipotesi (\(\mathcal{H}\))**: L'insieme di tutte le funzioni teoricamente esprimibili dal modello scelto.
2. **Parametri (\(\Theta\) o \(w\))**: I coefficienti numerici o le soglie logiche che identificano una specifica funzione \(h\) all'interno di \(\mathcal{H}\).
3. **Algoritmo di Ottimizzazione/Training**: Il procedimento iterativo che modifica i parametri \(\Theta\) per trovare l'ipotesi \(h \in \mathcal{H}\) che minimizza una funzione di errore sui dati.

---

### 2. Cos'è concretamente lo Spazio delle Ipotesi (\(\mathcal{H}\))?

Lo **spazio delle ipotesi** \(\mathcal{H} = {h \mid h: X \to Y}\) rappresenta la "tavolozza" di funzioni tra cui l'algoritmo può scegliere. Scegliere una determinata famiglia di modelli significa **fissare a priori i confini matematici di \(\mathcal{H}\)**.

#### A. Nei Modelli Lineari (Regressione / Classificazione)

Nelle tecniche lineari, \(\mathcal{H}\) contiene tutte le funzioni composte da combinazioni lineari pesate delle feature d'ingresso: \[y = w_1 x_1 + w_2 x_2 + \dots + w_N x_N + b = w^T x + b\]

_Perché si parla di Rette, Piani o Iperpiani?_ Il nome geometrico della funzione appartenente a \(\mathcal{H}\) dipende unicamente da **quante feature d'ingresso (\(N\))** stiamo considerando contemporaneamente:

- **1 Feature (\(x_1\))** \(\to\) \(y = w_1 x_1 + b\): nello spazio cartesiano a 2D \((x_1, y)\), la funzione definisce una **retta**.
- **2 Feature (\(x_1, x_2\))** \(\to\) \(y = w_1 x_1 + w_2 x_2 + b\): nello spazio tridimensionale 3D \((x_1, x_2, y)\), la funzione definisce un **piano**.
- **\(N\) Feature (\(x_1, \dots, x_N\))**: in un uno spazio a \(N+1\) dimensioni, la funzione definisce un **iperpiano**.

> **Nella Classificazione Lineare**: La **frontiera di decisione** (_decision boundary_) espressa dall'equazione \(w^T x + b = 0\) divide lo spazio delle feature in due semispazi mediante una linea dritta (2D), un piano piatto (3D) o un iperpiano (\(N\)D).

#### B. Negli Alberi di Decisione

Negli alberi di decisione, \(\mathcal{H}\) contiene **tutte le combinazioni di regole condizionali e logiche (IF-THEN)** costruibili sugli attributi.

---

### 3. La Geometria degli Alberi: "Riquadri e Blocchi Paralleli agli Assi"

A differenza dei modelli lineari (che possono tracciare rette o piani obliqui), l'albero di decisione valuta **una singola feature isolata alla volta** in ogni nodo interno (es. \(x_i < \Theta\)).

Questa caratteristica strutturale determina la forma geometrica di \(\mathcal{H}\):

- **In 2D (2 feature \(x_1, x_2\))**:
    1. Un controllo su \(x_1 < \Theta_1\) traccia una **linea verticale** sul piano cartesiano (parallela all'asse \(x_2\)).
    2. Un controllo su \(x_2 < \Theta_2\) traccia una **linea orizzontale** (parallela all'asse \(x_1\)).
    3. Intersecando questi tagli ortogonali, l'albero suddivide l'intero piano cartesiano in una griglia di **riquadri/rettangoli**.
- **In 3D (3 feature \(x_1, x_2, x_3\))**: I tagli avvengono tramite piani ortogonali agli assi, affettando lo spazio tridimensionale in tanti **blocchi/parallelepipedi**.
- **In \(N\)D (\(N\) feature)**: Lo spazio vettoriale viene partizionato in **iper-rettangoli paralleli agli assi**.

---

### 4. Dati e Decisioni: Come l'albero assegna un valore a ciascun riquadro

Per capire come viene presa una decisione all'interno di un riquadro, occorre chiarire la natura dei dati nel grafico:

#### A. La natura dei dati nel piano cartesiano

Nel piano cartesiano formato dalle feature d'ingresso \((x_1, x_2)\), i dati di addestramento **non sono uniti da una linea o da una curva matematica continua**. Si presentano invece come un insieme di **punti discreti dispersi** (_scatter plot_), dove ogni punto possiede le sue coordinate \((x_1, x_2)\) e un'etichetta target \(Y\) (rappresentata ad esempio da un colore: **Pallino Blu** vs **Pallino Rosso**).

#### B. L'assegnazione della decisione al riquadro

Quando l'albero applica i suoi tagli e isola un riquadro (che corrisponde a un nodo foglia dell'albero), all'interno di quel riquadro cade una porzione dei punti del dataset:

1. **In Classificazione (Regola della Maggioranza)**:
    - L'albero conta la frequenza delle classi dentro il riquadro.
    - Se un riquadro contiene 15 punti Blu e 2 punti Rossi, la classe maggioritaria è "Blu".
    - L'albero assegna a **l'intero riquadro** un'unica decisione costante: **"Classe Blu"**.
2. **In Regressione (Valore Medio)**:
    - L'albero calcola la media aritmetica dei valori target \(y\) di tutti i punti contenuti nel riquadro.
    - L'albero assegna a **tutto il riquadro** un unico valore predittivo pari a quella media.

#### C. L'effetto "Mosaico" e le predizioni su nuovi dati

L'albero trasforma lo spazio delle feature in un **mosaico a tessere monocolore**:

- Quando si vuole fare una predizione su un **nuovo punto di test** con coordinate \((x_1^{\text{nuovo}}, x_2^{\text{nuovo}})\), l'albero si limita a verificare in quale riquadro/tessera cade quel punto.
- Il nuovo punto riceverà esattamente l'unica decisione associata a quel riquadro.

---

### 5. Sintesi del confronto tra Modelli

|Concetto|Modello Lineare (es. Regressione Lineare/Logistica)|Albero di Decisione|
|:--|:--|:--|
|**Spazio delle Ipotesi (\(\mathcal{H}\))**|Famiglia di funzioni lineari \(w^T x + b\)|Insieme di regole condizionali logiche IF-THEN|
|**Elemento Geometrico**|**Retta** (1D), **Piano** (2D), **Iperpiano** (\(N\)D)|**Riquadri/Rettangoli** (2D), **Blocchi** (3D), **Iper-rettangoli** (\(N\)D)|
|**Frontiera di Decisione**|Singolo taglio piatto (lineare o inclinato)|Confine di separazione "a gradini" ortogonale agli assi|
|**Processo di Addestramento**|Minimizzazione dell'errore tramite **discesa del gradiente** o minimi quadrati|Costruzione ricorsiva top-down basata su **riduzione dell'entropia** o **impurità di Gini**|
