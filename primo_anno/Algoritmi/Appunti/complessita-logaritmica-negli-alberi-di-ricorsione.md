[[UNIBO_ricky/primo_anno/Algoritmi/Appunti/Algoritmi e strutture dati|← Algoritmi e strutture dati]]

# Complessità Logaritmica negli Alberi di Ricorsione

Il costo totale di un albero di ricorsione si valuta sommando il costo di ciascun livello. Esso corrisponde al prodotto tra il numero di nodi attivi per livello (larghezza) e il numero totale di livelli (altezza) dell’albero.

### Passaggi matematici per il calcolo della complessità $O(\log n)$:

1. **Il costo di un singolo livello è costante $O(1)$:**
A ogni livello dell’albero di ricorsione si hanno al massimo 4 istanze attive. Le operazioni eseguite all’interno di ciascuna istanza (controlli condizionali, calcolo del punto medio `m = Floor((i+j)/2)`) richiedono tempo costante $O(1)$. Il lavoro totale svolto per ciascun livello è quindi:
    
    $$
    4 \text{ istanze} \times O(1) = O(1)
    $$
    
2. **Il numero totale di livelli è $\log n$:**
Poiché ad ogni chiamata l’input viene dimezzato (`m = Floor((i+j)/2)`), il numero massimo di livelli dell’albero di ricorsione è per definizione logaritmico, ossia $\log_2 n$.
3. **Il prodotto finale:**
Dato che ogni livello richiede tempo costante $O(1)$ e vi sono $\log n$ livelli, il costo complessivo dell’algoritmo è pari a:
    
    $$
    O(1) \times \log n = O(\log n)
    $$
    

### Confronto con il Merge Sort

In un albero divide-et-impera classico (come il [[Algoritmi di ordinamento#MergeSort|Merge Sort]]), il numero di nodi cresce esponenzialmente a ogni livello (1, 2, 4, 8, 16…), determinando una struttura triangolare che si espande verso il basso con un costo totale di $O(n)$ o $O(n \log n)$.

In presenza di casi base che interrompono anticipatamente la ricorsione (pruning), la sequenza di nodi attivi per livello si stabilizza ad un numero costante (ad esempio, 1, 2, 4, 4, 4…). L’albero non si allarga esponenzialmente, ma si riduce a percorsi limitati con al più 4 blocchi attivi per livello. La somma totale delle operazioni dipende quindi unicamente dall’altezza dell’albero ($\log n$), confermando la complessità $O(\log n)$.