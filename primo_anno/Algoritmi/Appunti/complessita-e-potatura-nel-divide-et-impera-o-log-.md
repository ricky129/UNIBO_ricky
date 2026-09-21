[[UNIBO_ricky/primo_anno/Algoritmi/Appunti/Algoritmi e strutture dati|← Algoritmi e strutture dati]]

# Complessità e Potatura nel Divide-et-Impera $O(\log n)$

Nell’analisi dei costi di un algoritmo divide-et-impera su array ordinati con casi base (pruning), si osserva quanto segue:

Il numero di blocchi che contengono valori a cavallo dei limiti di suddivisione (es. soglia inferiore $A$ o soglia superiore $B$) e che richiedono un’ulteriore partizione è al massimo 2 per ciascun livello.
In particolare, al più un blocco si troverà a cavallo del valore $A$, e al più un blocco a cavallo del valore $B$.

Poiché ciascuno di questi 2 blocchi si suddivide in due parti, si generano al massimo 4 nuove chiamate ricorsive attive per il livello successivo dell’albero.

In sintesi, ad ogni livello dell’albero di ricorsione al più 4 istanze della funzione vengono eseguite, in quanto al massimo due effettuano le chiamate ricorsive.

Questo comportamento descrive l’efficacia del divide-et-impera su array ordinati in combinazione con il pruning: indipendentemente dalla dimensione dell’input, a ogni livello si avranno al massimo 2 blocchi da partizionare ulteriormente, producendo non più di 4 chiamate per il livello successivo. Poiché l’altezza dell’albero di ricorsione è logaritmica, il costo totale dell’algoritmo è limitato a $O(\log n)$.