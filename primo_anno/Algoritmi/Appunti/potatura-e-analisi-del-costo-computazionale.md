[[UNIBO_ricky/primo_anno/Algoritmi/Appunti/Algoritmi e strutture dati|← Algoritmi e strutture dati]]

# Potatura e Analisi del Costo Computazionale

Tutti gli algoritmi ricorsivi (incluso il Merge Sort o il Quick Sort) hanno dei casi base che fermano la ricorsione (ad esempio, quando la dimensione del sotto-array arriva a 1 o 0, cioè $n \le 1$).

La condizione per cui si applica l’analisi per livelli al posto del Master Theorem è la presenza di casi base che permettono una terminazione anticipata (pruning) su input di grandi dimensioni.

### Differenze pratiche:

1. **Quando usare l’equazione classica (es. Merge Sort, Master Theorem):**
Nel Merge Sort, l’algoritmo si sdoppia obbligatoriamente fino a quando non arriva ai singoli elementi. Il caso base ($n \le 1$) scatta solo sulle foglie dell’albero. Di conseguenza, tutti i nodi si sdoppiano e l’equazione $aT(n/b) + f(n)$ modella perfettamente l’esplosione esponenziale dei rami.
2. **Quando usare l’analisi per livelli (es. `ContaArray`):**
In algoritmi che operano su array ordinati, i casi base logici (`if / else if`) possono attivarsi molto prima di arrivare alle foglie, bloccando la ricorsione su interi sotto-array. Questo fenomeno, chiamato “potatura” (o *pruning*), si basa sul fatto che l’ordinamento dell’array consente di dedurre le proprietà di un blocco di elementi esaminando solo il primo e l’ultimo, interrompendo così l’albero in anticipo.

### Regola pratica:

Per un algoritmo *divide-et-impera*:
- Se l’algoritmo fa le chiamate ricorsive a prescindere dal contenuto dei dati, e si ferma solo quando l’array ha dimensione unitaria, si usa il **Master Theorem**.
- Se l’algoritmo lavora su un array **ordinato** e ci sono delle condizioni per cui scarta o accetta in blocco interi sotto-array senza scendere fino ai singoli elementi, il Master Theorem non è applicabile poiché sovrastimerebbe il costo. Si utilizza in questo caso l’analisi livello per livello, dimostrando che a ogni profondità sopravvive solo un numero costante di istanze (ad esempio 4), limitando il costo globale a $O(\log n)$.