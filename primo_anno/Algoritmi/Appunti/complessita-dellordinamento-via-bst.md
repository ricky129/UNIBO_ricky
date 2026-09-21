[[UNIBO_ricky/primo_anno/Algoritmi/Appunti/Algoritmi e strutture dati|← Algoritmi e strutture dati]]

La determinazione della complessità per la costruzione di un Albero Binario di Ricerca (BST) si basa sul limite inferiore per l’ordinamento comparativo.

### 1. Ordinamento tramite BST (BST-Sort)

L’ordinamento basato su BST (BST-Sort) è un algoritmo comparativo composto da due fasi:
1. Prende un array non ordinato e costruisce un [[Alberi Binari#Alberi binari di ricerca|Albero Binario di Ricerca (BST)]] tramite inserimenti successivi (`BSTBUILD`). Per posizionare i nodi (a destra o a sinistra), si confrontano i valori delle chiavi.
2. Esegue una [[Alberi Binari#In-ordine|visita in-order]] (visita simmetrica) dell’albero, che restituisce gli elementi in ordine crescente.

Poiché il processo dipende dai confronti eseguiti durante la costruzione dell’albero, l’intero algoritmo rientra nella classe degli algoritmi di ordinamento per confronto.

### 2. Il Teorema del limite inferiore $\Omega(n\log n)$

Ogni algoritmo di ordinamento basato sul confronto richiede $\Omega(n \log n)$ confronti nel caso pessimo. La dimostrazione si basa sul modello dell’**albero di decisione**:
- Qualsiasi algoritmo di ordinamento che usa confronti può essere rappresentato come un albero binario in cui ogni nodo interno rappresenta un confronto ($A \le B$) e ogni ramo rappresenta la risposta (Sì/No).
- Le foglie rappresentano tutte le possibili permutazioni degli elementi dell’array. Un array di $n$ elementi ha $n!$ permutazioni, quindi l’albero deve avere almeno $n!$ foglie.
- Un albero binario con $k$ foglie ha altezza minima pari a $\log_2 k$. Nel nostro caso, l’altezza minima è $\log_2(n!)$, che asintoticamente equivale a $\Omega(n \log n)$.
- Poiché l’altezza rappresenta il numero di confronti nel caso pessimo, nessun algoritmo basato sul confronto può essere più veloce di $\Omega(n \log n)$.

### 3. La complessità di costruzione del BST

Essendo BST-Sort un algoritmo comparativo, il suo costo nel caso pessimo deve essere $\Omega(n \log n)$. Poiché il costo totale di BST-Sort è dato dalla somma del costo di costruzione del BST ($f(n)$) e del costo della visita in-order (che costa $\Theta(n)$), si ha un costo complessivo pari a $\Omega(f(n) + n)$.

Per soddisfare il limite inferiore di $\Omega(n \log n)$, è matematicamente necessario che la costruzione dell’albero ($f(n)$) richieda tempo $\Omega(n \log n)$ nel caso pessimo. In sintesi, riducendo il problema dell’ordinamento alla costruzione di un BST, quest’ultimo eredita i limiti matematici degli algoritmi di ordinamento per confronto.

> [!NOTE]
> Nel caso pessimo con elementi già ordinati o quasi, un BST non bilanciato degenera in una lista con altezza $O(n)$, portando il costo a $O(n^2)$. Per garantire un'altezza logaritmica e mantenere il tempo di ordinamento a $\Theta(n \log n)$, si impiegano strutture auto-bilancianti come gli [[Alberi AVL]].