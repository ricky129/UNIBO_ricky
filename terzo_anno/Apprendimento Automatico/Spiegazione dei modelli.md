### 1. Cos'è formalmente un "Modello" in Machine Learning?

In informatica e matematica, l'apprendimento automatico affronta problemi di **approssimazione di funzioni**. Dato un insieme di esempi di addestramento, il cosiddetto _training set_, composti da coppie input-output:
$$\mathcal{D} = \{(x^{(1)}, y^{(1)}), (x^{(2)}, y^{(2)}), \dots, (x^{(m)}, y^{(m)})\}$$
dove $x \in X$ è un vettore di attributi o feature e $y \in Y$ è l'etichetta, discreta in classificazione e continua in regressione, l'obiettivo è stimare una funzione target sconosciuta $f: X \to Y$, oppure una probabilità condizionata $P(Y \mid X)$.

Un **modello** è l'infrastruttura formale che permette di **specificare e calcolare una funzione $h$ all'interno di uno Spazio delle Ipotesi $\mathcal{H}$**.
Il modello è definito da:

1. **Spazio delle Ipotesi $\mathcal{H}$**: l'insieme di tutte le funzioni teoricamente esprimibili dal modello scelto.
2. **Parametri $\Theta$ o $w$**: i coefficienti numerici o le soglie logiche che identificano una specifica funzione $h$ all'interno di $\mathcal{H}$.
3. **Algoritmo di Ottimizzazione o Addestramento**: il procedimento iterativo che modifica i parametri $\Theta$ per trovare l'ipotesi $h \in \mathcal{H}$ che minimizza una funzione di errore sui dati.

---

### 2. Cos'è concretamente lo Spazio delle Ipotesi $\mathcal{H}$?

Lo **spazio delle ipotesi** $\mathcal{H} = \{h \mid h: X \to Y\}$ rappresenta la "tavolozza" di funzioni tra cui l'algoritmo può scegliere. Scegliere una determinata famiglia di modelli significa **fissare a priori i confini matematici di $\mathcal{H}$**.

#### A. Nei Modelli Lineari per Regressione e Classificazione

Nelle tecniche lineari, $\mathcal{H}$ contiene tutte le funzioni composte da combinazioni lineari pesate delle feature d'ingresso:
$$y = w_1 x_1 + w_2 x_2 + \dots + w_N x_N + b = w^T x + b$$

_Perché si parla di Rette, Piani o Iperpiani?_ Il nome geometrico della funzione appartenente a $\mathcal{H}$ dipende unicamente dal **numero $N$ di feature d'ingresso** considerate contemporaneamente:

- **1 Feature $x_1$**: la relazione $y = w_1 x_1 + b$ nello spazio cartesiano bidimensionale $(x_1, y)$ definisce una **retta**.
- **2 Feature $x_1$ e $x_2$**: la relazione $y = w_1 x_1 + w_2 x_2 + b$ nello spazio tridimensionale $(x_1, x_2, y)$ definisce un **piano**.
- **$N$ Feature $x_1, \dots, x_N$**: in uno spazio a $N+1$ dimensioni, la funzione definisce un **iperpiano**.

> **Nella Classificazione Lineare**: la **frontiera di decisione**, o _decision boundary_, espressa dall'equazione $w^T x + b = 0$ divide lo spazio delle feature in due semispazi mediante una linea retta in 2D, un piano piatto in 3D o un iperpiano in uno spazio a $N$ dimensioni.

#### B. Negli Alberi di Decisione

Negli alberi di decisione, $\mathcal{H}$ contiene **tutte le combinazioni di regole condizionali e logiche di tipo IF-THEN** costruibili sugli attributi.

---

### 3. La Geometria degli Alberi: Riquadri e Blocchi Paralleli agli Assi

A differenza dei modelli lineari, capaci di tracciare rette o piani obliqui, l'albero di decisione valuta **una singola feature isolata alla volta** in ogni nodo interno, come nel caso della condizione $x_i < \Theta$.

#### A. Il legame tra la struttura ad Albero e lo Spazio Geometrico

Per comprendere a fondo il modello è fondamentale cogliere la corrispondenza diretta tra la struttura a grafo dell'albero e la geometria dei dati:

- **Nodo Radice**: è il punto di partenza dell'albero e contiene l'intero dataset, corrispondendo all'**intero spazio geometrico delle feature**.
- **Nodo Interno o Nodo Padre**: rappresenta un determinato **riquadro** prima di essere suddiviso, in cui viene valutata una regola di decisione, ad esempio $x_i < \Theta$.
- **Rami e Nodi Figli**: la regola binaria genera due diramazioni. Ciascun ramo conduce a un **nuovo nodo figlio** (il figlio sinistro per $x_i < \Theta$, il figlio destro per $x_i \ge \Theta$). Geometricamente, i due nodi figli sono i **due sotto-riquadri** ottenuti tracciando la linea di taglio dentro il riquadro padre.
- **Nodi Foglia**: sono i nodi terminali in cui l'albero non effettua ulteriori tagli; geometricamente corrispondono ai **riquadri finali del mosaico** a cui viene assegnata la classe o il valore predetto.

Ogni suddivisione dello spazio corrisponde quindi all'espansione di un nodo dell'albero in due nodi figli.

#### B. La suddivisione dello spazio al variare delle dimensioni

Questa caratteristica strutturale di valutare una sola feature alla volta determina la forma geometrica di $\mathcal{H}$:

- **In 2D, con due feature $x_1$ e $x_2$**:
    1. Un controllo su $x_1 < \Theta_1$ traccia una **linea verticale** sul piano cartesiano, parallela all'asse $x_2$.
    2. Un controllo su $x_2 < \Theta_2$ traccia una **linea orizzontale**, parallela all'asse $x_1$.
    3. Intersecando questi tagli ortogonali, l'albero suddivide l'intero piano cartesiano in una griglia di **rettangoli o riquadri**.
- **In 3D, con tre feature $x_1, x_2, x_3$**: i tagli avvengono tramite piani ortogonali agli assi, affettando lo spazio tridimensionale in molteplici **blocchi o parallelepipedi**.
- **In $N$D, con $N$ feature**: lo spazio vettoriale viene partizionato in **iper-rettangoli paralleli agli assi**.

---

### 4. Dati e Decisioni: Come l'albero assegna un valore a ciascun riquadro

Per capire come viene presa una decisione all'interno di un riquadro, occorre chiarire la natura dei dati nel grafico:

#### A. La natura dei dati nel piano cartesiano: Feature e Assi rispetto a Target e Colori

Nel piano cartesiano formato dalle feature d'ingresso $x_1$ e $x_2$, i dati di addestramento **non sono uniti da una linea o da una curva matematica continua**. Si presentano invece come un insieme di **punti discreti dispersi**, uno _scatter plot_, in cui ogni punto possiede le sue coordinate $(x_1, x_2)$ e un'etichetta target $Y$, indicata visivamente da un colore come un **pallino blu** o un **pallino rosso**.

> [!IMPORTANT] Chiarimento fondamentale: i punti blu e rossi NON rappresentano le feature $x_1$ e $x_2$
> Per chiarire la differenza nel modo più semplice e concreto possibile:
> 
> 1. **Le Feature $x_1$ e $x_2$ sono gli assi del grafico, ovvero le sue coordinate**:  
>    Le feature sono gli attributi di input che descrivono ciascun dato. Nel grafico a due dimensioni:
>    * **$x_1$** è l'**asse orizzontale**, ad esempio l'Età di una persona.
>    * **$x_2$** è l'**asse verticale**, ad esempio il Reddito annuale.  
>    Ogni singolo punto sul grafico possiede sia un valore per $x_1$ sia un valore per $x_2$. Di conseguenza, le due feature determinano unicamente la **posizione spaziale $(x_1, x_2)$** del punto nel piano.
> 
> 2. **Il colore del punto rappresenta l'etichetta target $Y$, ossia la classe**:  
>    Il colore individua la categoria o il risultato finale $Y$ che il modello di apprendimento supervisionato deve imparare a predire:
>    * **Punto Blu**: rappresenta la **Classe 1**, ad esempio *"Persona che ha acquistato l'auto"*.
>    * **Punto Rosso**: rappresenta la **Classe 0**, ad esempio *"Persona che NON ha acquistato l'auto"*.
> 
> **Un esempio pratico per visualizzarlo:**  
> Immaginiamo due persone presenti nel dataset di addestramento:
> * **Persona A**: ha un'età di 40 anni ($x_1 = 40$) e un reddito di 60.000 € ($x_2 = 60.000$), e ha acquistato l'auto con esito $Y = \text{"Sì"}$. Sul grafico apparirà un **punto blu** collocato alle coordinate $(40, 60.000)$.
> * **Persona B**: ha un'età di 20 anni ($x_1 = 20$) e un reddito di 15.000 € ($x_2 = 15.000$), e non ha acquistato l'auto con esito $Y = \text{"No"}$. Sul grafico apparirà un **punto rosso** collocato alle coordinate $(20, 15.000)$.
> 
> **Come si collega questo all'Albero di Decisione?**  
> Nel piano cartesiano si trovano decine o centinaia di punti blu e rossi dispersi in base alle loro coordinate $(x_1, x_2)$.  
> L'albero di decisione traccia linee verticali e orizzontali con l'obiettivo di **raggruppare i punti in riquadri il più possibile puri**:
> * Se un riquadro contiene il 90% di punti blu, l'albero etichetta l'intero riquadro come "Blu".
> * Di fronte a un **nuovo cliente** con una determinata età $x_1$ e reddito $x_2$, l'albero verifica in quale riquadro ricade quella posizione e predice la classe corrispondente, stabilendo se sarà blu (acquisto effettuato) o rosso (nessun acquisto).

#### B. L'assegnazione della decisione al riquadro

Quando l'albero applica i suoi tagli e isola un riquadro, corrispondente a un nodo foglia della struttura ad albero, all'interno di quella regione ricade una porzione dei dati:

1. **In Classificazione, tramite Regola della Maggioranza**:
    - L'albero conta la frequenza delle classi dentro il riquadro.
    - Se un riquadro contiene 15 punti Blu e 2 punti Rossi, la classe maggioritaria è "Blu".
    - L'albero assegna a **l'intero riquadro** un'unica decisione costante, ossia **"Classe Blu"**.
2. **In Regressione, tramite Valore Medio**:
    - L'albero calcola la media aritmetica dei valori target $y$ di tutti i punti contenuti nel riquadro.
    - L'albero assegna a **tutto il riquadro** un unico valore predittivo pari a tale media.

#### C. L'effetto "Mosaico" e le predizioni su nuovi dati

L'albero trasforma lo spazio delle feature in un **mosaico a tessere monocolore**:

- Per effettuare una predizione su un **nuovo punto di test** con coordinate $(x_1^{\text{nuovo}}, x_2^{\text{nuovo}})$, l'albero verifica semplicemente in quale tessera del mosaico ricade il punto.
- Il nuovo punto riceverà esattamente la decisione associata a quel riquadro.

---

### 5. Algoritmo di Divisione: Come l'albero sceglie dove tagliare

L'algoritmo decide dove tracciare la linea di divisione, ovvero se dividere secondo la condizione $x_i < \Theta$ oppure $x_i \ge \Theta$, valutando tutte le combinazioni possibili di feature e soglie e scegliendo quella che **massimizza la purezza dei due sotto-riquadri generati**, minimizzando quindi il disordine interno dei dati.

Il processo matematico e algoritmico si articola in quattro passaggi principali:

#### 1. La misura del disordine: Entropia o Impurità di Gini

Per quantificare quanto i punti dentro un riquadro siano mescolati tra classi diverse, l'algoritmo utilizza una metrica di impurità:

- **Entropia $H(Y)$**: misura il grado di disordine o di casualità dell'informazione:
  $$H(Y) = -\sum_{i=1}^n P(Y=i) \log_2 P(Y=i)$$
  - Se un riquadro contiene il 50% di punti Blu e il 50% di Rossi, l'entropia è **massima, con $H = 1$**, rappresentando la condizione di massimo disordine.
  - Se un riquadro contiene solo punti di un'unica classe, l'entropia è **minima, con $H = 0$**, rappresentando la condizione di massimo ordine.
- **Impurità di Gini $I_G$**: una comune alternativa all'entropia che calcola la probabilità che un elemento scelto casualmente sia classificato in modo errato:
  $$I_G = 1 - \sum_{i=1}^m f_i^2$$
  dove $f_i$ indica la frazione di dati appartenenti alla categoria $i$.

---

#### 2. L'obiettivo: Massimizzare il Guadagno Informativo o Information Gain

Quando l'algoritmo valuta di dividere un riquadro (che rappresenta il nodo padre dell'albero) mediante una soglia $\Theta$ sulla feature $x_i$, genera due sotto-riquadri (i due nodi figli: sinistro per $x_i < \Theta$ e destro per $x_i \ge \Theta$).

Per quantificare il miglioramento dell'ordine rispetto alla situazione di partenza, l'algoritmo calcola il **Guadagno Informativo $I(Y, X_i)$**, definito come la differenza tra l'entropia del nodo padre $H(Y)$ e l'**entropia condizionata pesata dei due nuovi nodi figli $H(Y \mid X_i)$**:
$$I(Y, X_i) = H(Y) - H(Y \mid X_i)$$

##### Cosa significa "Entropia condizionata pesata"?
- **Condizionata ($H(Y \mid X_i)$)**: misura il disordine residuo sulla variabile target $Y$ una volta che condizioniamo l'osservazione all'esito del test, sapendo cioè in quale dei due rami/sotto-riquadri è finito ciascun punto.
- **Pesata (o ponderata)**: i due nodi figli quasi mai contengono lo stesso numero di dati. L'entropia di ciascun nodo figlio contribuisce alla media in proporzione al numero di esempi che vi sono ricaduti.

Se il nodo padre contiene complessivamente $N$ punti, dei quali $N_{\text{sin}}$ finiscono nel figlio sinistro ($x_i < \Theta$) e $N_{\text{des}}$ finiscono nel figlio destro ($x_i \ge \Theta$), la formula esplicita è:
$$H(Y \mid X_i) = \frac{N_{\text{sin}}}{N} H(Y_{\text{sin}}) + \frac{N_{\text{des}}}{N} H(Y_{\text{des}})$$

dove $H(Y_{\text{sin}})$ e $H(Y_{\text{des}})$ sono le entropie calcolate separatamente sui dati contenuti nei rispettivi nodi figli.

L'algoritmo cerca la combinazione di feature e soglia che rende minima l'entropia condizionata $H(Y \mid X_i)$, massimizzando così il Guadagno Informativo $I(Y, X_i)$.

---

#### 3. Come vengono generate e provate le soglie candidate $\Theta$?

Se una feature $x_i$ è continua, ad esempio l'Età o il Reddito, esistono infiniti valori numerici possibili. L'algoritmo rende la ricerca finita ed efficiente tramite tre passaggi:

1. **Ordinamento**: ordina tutti i punti del dataset rispetto ai valori osservati per la feature $x_i$.
2. **Identificazione dei valori medi**: individua le soglie candidate $\Theta$ calcolando i punti medi tra valori consecutivi dei dati nel training set. Se ad esempio le età osservate tra due punti vicini con classi diverse sono $28$ e $32$, viene proposta la soglia candidata $\Theta = 30$.
3. **Calcolo del guadagno su tutte le coppie**: calcola il Guadagno Informativo per **ogni feature $x_i$ e per ogni soglia candidata $\Theta$**.

---

#### 4. La decisione finale tramite Algoritmo Greedy

Alla fine del confronto, l'algoritmo segue una strategia greedy, compiendo la scelta localmente ottima a ogni singolo passaggio: individua la specifica combinazione della feature $x_i$ e della soglia $\Theta$ che ha ottenuto il valore più alto di Guadagno Informativo, oppure la maggiore riduzione dell'impurità di Gini.

Tale valore $\Theta$ diventa il piano di taglio $x_i = \Theta$ che suddivide la regione corrente nei due sotto-riquadri $x_i < \Theta$ e $x_i \ge \Theta$. Il procedimento viene poi applicato ricorsivamente su ciascun sotto-riquadro fino a quando i nodi diventano completamente puri o viene soddisfatto un criterio di arresto.

---

### 6. Sintesi del confronto tra Modelli

|Concetto|Modello Lineare come Regressione Lineare o Logistica|Albero di Decisione|
|:--|:--|:--|
|**Spazio delle Ipotesi $\mathcal{H}$**|Famiglia di funzioni lineari $w^T x + b$|Insieme di regole condizionali logiche IF-THEN|
|**Elemento Geometrico**|**Retta** in 1D, **Piano** in 2D, **Iperpiano** in $N$D|**Rettangoli o riquadri** in 2D, **Blocchi** in 3D, **Iper-rettangoli** in $N$D|
|**Frontiera di Decisione**|Singolo taglio piatto, sia esso lineare o inclinato|Confine di separazione "a gradini", ortogonale agli assi|
|**Processo di Addestramento**|Minimizzazione dell'errore tramite discesa del gradiente o minimi quadrati|Costruzione ricorsiva top-down basata su riduzione dell'entropia o impurità di Gini|
