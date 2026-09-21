[[UNIBO_ricky/primo_anno/Algoritmi/Appunti/Algoritmi e strutture dati|← Algoritmi e strutture dati]]

### Selection Sort

Se l'Insertion Sort richiama l'immagine di un mazzo di carte che viene ordinato una carta alla volta inserendola nel punto giusto (per un'implementazione ricorsiva in C su liste, vedi: [[UNIBO_ricky/primo_anno/Algoritmi/StruttureDatiElementari/es.c|es.c]]), il **Selection Sort** può essere visualizzato come l'ordinamento di una fila di persone per altezza attraverso una ricerca sistematica.

Immagina di avere una fila di 10 persone disordinate e di volerle ordinare dalla più bassa alla più alta:

1. **Scansione**: Parti dall'inizio della fila e percorri con lo sguardo tutta la fila per individuare la persona **più bassa in assoluto**;
2. **Scambio**: Una volta trovata, le fai scambiare il posto con la persona che si trova attualmente nella prima posizione;
3. **Avanzamento**: Ora la prima posizione è "fissata". Ti sposti alla seconda posizione e ripeti la ricerca tra le persone rimanenti (dalla 2ª alla 10ª) per trovare la più bassa tra loro;
4. **Ripetizione**: La scambi con chi occupa la seconda posizione e prosegui così fino alla fine della fila.

## MergeSort

![image.png](Algoritmi%20di%20ordinamento/image.png)

- **Divisione**: l'algoritmo calcola l'indice mediano q (arrotondato per difetto) per dividere l'array $A[p…r]$ in due metà;
- **Ricorsione**: le chiamate alle righe 4 e 5 continuano a dividere i sotto-array fino a raggiungere la dimensione unitaria (caso base già ordinato);
- **La Fase di MERGE**: l'ordinamento effettivo avviene durante la risalita della ricorsione, dove la funzione `MERGE` combina due sotto-array adiacenti già ordinati ($A[p \dots q]$ e $A[q+1 \dots r]$) in un unico blocco ordinato;
- **Confronto e Fusione**: all'interno di `MERGE`, gli elementi delle due metà vengono confrontati uno a uno e posizionati correttamente in un array ausiliario $B$;
- **Gestione dei Residui**: se una delle due metà si esaurisce prima dell'altra, i cicli `while` provvedono ad accodare in $B$ tutti gli elementi rimanenti della metà non ancora terminata;
- **Copia finale**: una volta completata la fusione in $B$, i dati vengono trasferiti nuovamente nell'array originale $A$;
- **Memoria e Complessità**: la procedura richiede spazio aggiuntivo $Θ(n)$ per l'array d'appoggio, mentre il tempo di esecuzione totale è $Θ(nlogn)$, derivante dalla somma delle operazioni nei vari livelli della ricorsione.

![image.png](Algoritmi%20di%20ordinamento/image%201.png)

### Equazione di ricorrenza

$$
T(n)=2T(n/2)+f(n)
$$

L'equazione di ricorrenza del MergeSort può essere risolta applicando il [[Limiti asintotici e Master Theorem|Master Theorem]] (con $a=2, b=2$ e $f(n)=\Theta(n)$), ottenendo la complessità asintotica $T(n) = \Theta(n \log n)$.

**1. Il coefficiente** $2$ **(Numero di chiamate)**
• **Riga 4**: `MERGESORT(A, p, q)`;
• **Riga 5**: `MERGESORT(A, q + 1, r)`.
Poiché ci sono **due** chiamate ricorsive indipendenti nel corpo della funzione, il coefficiente davanti a $T$ è **2**.
**2. L'argomento** $n/2$ **(Dimensione del problema)**
L'argomento dipende da come viene calcolato $q$:
• **Riga 3**: $q = \lfloor (p+r)/2 \rfloor$.
Poiché $q$ è la metà esatta (o quasi, per via della parte intera) della distanza tra $p$ e $r$, le chiamate alle righe 4 e 5 agiscono su un numero di elementi che è matematicamente $n/2$. Se la riga 3 avesse diviso l'array in tre parti, l'argomento sarebbe stato $n/3$.
**3. Il termine** $f(n)$ **(Il lavoro non ricorsivo)**
Qui guardi cosa succede "fuori" dalle chiamate ricorsive all'interno della stessa funzione:
• **Righe 3 e 2**: Operazioni elementari di confronto e assegnamento (costo costante $\Theta(1)$);
• **Riga 7**: Chiamata a `MERGE(A, p, q, r)`.
Dall'analisi della funzione `MERGE` (seconda immagine), sappiamo che essa esegue un numero di iterazioni pari a $r - p + 1$ per fondere e ricopiare gli elementi. Poiché $r - p + 1$ è la definizione stessa di $n$ (la dimensione del sotto-array corrente), il costo di questa riga è linearmente proporzionale a $n$, ovvero $\Theta(n)$.

## QuickSort

![image.png](Algoritmi%20di%20ordinamento/image%202.png)

La complessità dell’intero metodo dipende completamente dalla scelta del pivot perché, contando una scelta arbitraria, potrebbe essere scelto come la testa o la coda dell’array, rendendo il codice $\Theta(n^2)$. Quindi: 1 il pivot viene scelto randomicamente in modo da non pensare più alla sua scelta arbitraria, e 2 come complessità viene scelto il caso medio, ovvero dove il pivot si pone a metà dell’array.

### Costo

$$
 T(n) = \frac{2}{n} \sum_{i=0}^{n-1} T(i) + \Theta(n)
$$

$\Theta(n)$: rappresenta il costo della riga 3, ovvero la funzione `PARTITION(A, p, r)`. Questa operazione scansiona l'intero intervallo una volta per spostare gli elementi, quindi il suo lavoro è proporzionale al numero di elementi $n$ coinvolti;

**Le chiamate ricorsive**: ****le righe 5 e 6 eseguono il lavoro sui due sotto-problemi. Se definiamo $i$ come il numero di elementi nel sotto-problema di sinistra ($p \dots q-1$), allora il sotto-problema di destra ($q+1 \dots r$) conterrà i restanti $n - 1 - i$ elementi. Il costo di queste due righe è quindi $T(i) + T(n - 1 - i)$.

![image.png](Algoritmi%20di%20ordinamento/image%203.png)

La nostra analisi del caso medio si basa sull'assunzione probabilistica che tutte le partizioni siano equiprobabili, mentre con la nostra strategia per la scelta del pivot il bilanciamento delle partizioni dipende dall'ordinamento iniziale del vettore in input. Array quasi ordinati comportano il caso pessimo in situazioni reali, array quasi ordinati sono più probabili di array totalmente disordinati.

# Alberi di decisione

![image.png](Algoritmi%20di%20ordinamento/image%204.png)

![image.png](Algoritmi%20di%20ordinamento/image%205.png)

Matematicamente, l'altezza di un albero con $n!$ foglie è almeno $\Omega(n \log n)$, il che prova che nessun algoritmo basato sui confronti può essere più veloce di così nel caso peggiore.
L’altezza di un albero binario è $\ge \log_2 k$.

## Counting sort

![image.png](Algoritmi%20di%20ordinamento/image%206.png)

Il termine $A[i] - a + 1$ viene utilizzato nel **CountingSort** per mappare i valori dell'array originale $A$, che appartengono a un intervallo generico $[a, b]$, negli indici dell'array ausiliario $B$, che solitamente partono da $1$.

Il counting sort scorre l'array dei contatori dal primo all'ultimo indice perché ha una cella per ogni numero possibile; e se dei numeri non ci sono nell'array originale ci sarà una cella vuota che verrà saltata.

### Pseudo-codice non stabile

![image.png](Algoritmi%20di%20ordinamento/image%207.png)

### Pseudocodice stabile

![image.png](Algoritmi%20di%20ordinamento/image%208.png)

### Riscalamento

• **Normalizzazione dell'intervallo**: se l'array $A$ contiene valori minimi $a$ diversi da 1 (ad esempio valori tra 100 e 110), l'operazione $A[i] - a$ "sposta" l'intervallo facendolo partire da $0$;
• **Adattamento agli indici (1-based)**: dato che lo pseudocodice utilizza array con indici che iniziano da $1$, si aggiunge $+1$ per garantire che il valore minimo $a$ corrisponda esattamente all'indice $1$ dell'array $B$;
• **Ottimizzazione dello spazio**: questo riscalamento permette di creare un array $B$ di dimensione $k = b - a + 1$, evitando di allocare memoria per indici inferiori al valore minimo presente in $A$.

### **Esempio di mappatura**

Se l'array $A$ contiene numeri nell'intervallo $[10, 15]$ ($a=10, b=15$):
• Il valore $10$ viene mappato in $10 - 10 + 1 = \mathbf{1}$;
• Il valore $15$ viene mappato in $15 - 10 + 1 = \mathbf{6}$.
In fase di riarrangiamento (righe 11-15), l'operazione viene invertita usando $i + a - 1$ per riportare l'indice dell'array $B$ al valore originale da memorizzare in $A$.
Il **riscalamento (**$x - a + 1$**)** serve per la **traslazione**. Sposta l'intero intervallo di valori per farlo combaciare con gli indici di un array partendo dall'inizio. È una funzione iniettiva (ogni valore originale ha un unico posto riservato nel nuovo intervallo).

### Costo

![image.png](Algoritmi%20di%20ordinamento/image%209.png)

# Costi

![image.png](Algoritmi%20di%20ordinamento/image%2010.png)