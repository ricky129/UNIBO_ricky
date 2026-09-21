[[UNIBO_ricky/primo_anno/Algoritmi/Appunti/Algoritmi e strutture dati|← Algoritmi e strutture dati]]

# Problema dello Zaino

Nell’algoritmo basato sulla programmazione dinamica per il problema dello zaino, le due matrici lavorano in modo complementare: la prima serve per calcolare progressivamente il valore ottimo, la seconda per tenere traccia delle singole scelte effettuate e poter ricostruire fisicamente la soluzione finale.

Ecco nel dettaglio come vengono utilizzate:

**1. La matrice di numeri (spesso denotata come $V$ o $P$)**
Questa struttura dati viene utilizzata per **memorizzare il valore delle soluzioni dei vari sottoproblemi**, calcolate in modo iterativo (bottom-up). Nello specifico, la generica cella $V[i, j]$ contiene il **massimo valore complessivo** che è possibile ottenere selezionando un sottoinsieme dei primi $i$ oggetti, inserendoli in uno zaino che ha una capacità massima pari a $j$.
Compilando questa matrice, l’algoritmo arriva a calcolare il valore della soluzione ottima del problema di partenza, il cui risultato finale si troverà nell’ultima cella in basso a destra, ovvero in $V[n, P]$ (dove $n$ è il numero totale degli oggetti a disposizione e $P$ è la capacità massima totale dello zaino).

**2. La matrice di booleani (spesso denotata come $K$)**
Questa tabella ausiliaria viene creata con le stesse identiche dimensioni della matrice numerica $V$, e viene utilizzata per rispondere alla domanda pratica: *“Quali specifici oggetti devo fisicamente mettere nello zaino per raggiungere il valore ottimo?”*.
In fase di calcolo, la cella $K[i, j]$ viene impostata a **$true$ se e solo se l’oggetto $i$-esimo è stato effettivamente scelto** per fare parte della soluzione ottima di quel preciso sottoproblema (andando a contribuire al valore $V[i, j]$), mentre viene impostata a $false$ in caso contrario.

Il vero scopo di questa matrice booleana si attiva **al termine del riempimento**, permettendo di stampare la soluzione ricostruendola a ritroso (backtracking):
* L’algoritmo parte dall’ultima cella valutata in basso a destra ($K[n, P]$).
* Se il valore trovato è $true$, significa che l’oggetto $i$ fa parte della soluzione e viene selezionato. A quel punto si scala la capacità residua dello zaino sottraendo il peso di quell’oggetto ($j = j - p[i]$) e si passa a valutare l’oggetto precedente salendo di una riga ($i = i - 1$).
* Se il valore trovato è $false$, significa che l’oggetto non è stato preso, e l’algoritmo passa semplicemente a valutare l’oggetto della riga precedente lasciando intatta la capacità dello zaino.

In sintesi, la matrice numerica ti permette di scoprire qual è il **profitto massimo assoluto**, mentre la matrice booleana ti permette di tracciare le decisioni per sapere **quali oggetti hanno generato quel profitto**.