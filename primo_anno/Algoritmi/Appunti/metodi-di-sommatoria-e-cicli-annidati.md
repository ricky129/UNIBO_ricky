[[UNIBO_ricky/primo_anno/Algoritmi/Appunti/Algoritmi e strutture dati|← Algoritmi e strutture dati]]

# Metodi di Sommatoria e Cicli Annidati

Per calcolare il costo totale dei cicli annidati è necessario impostare una sommatoria. La moltiplicazione diretta (es. $n \times n = n^2$) è una scorciatoia applicabile solo quando il ciclo interno esegue sempre lo stesso numero di iterazioni, indipendentemente dal ciclo esterno.

Quando invece il numero di iterazioni del ciclo interno varia in base all’indice del ciclo esterno, occorre risolvere la sommatoria passo dopo passo. Il costo risultante può essere lineare ($\Theta(n)$) o quadratico ($\Theta(n^2)$) a seconda del comportamento dell’indice.

### Caso 1: Si fa la somma e il costo diventa lineare (es. BFS o DFS)

Questo scenario si analizza tramite il **metodo dell’aggregazione**. Si applica quando le iterazioni del ciclo interno, se sommate su tutto l’arco del programma, non possono superare un limite massimo globale fisso.

Un esempio classico è rappresentato dalle **visite dei grafi (BFS o DFS)**:
- Il ciclo esterno scorre tutti gli $n$ nodi.
- Il ciclo interno scorre i vicini del nodo corrente (eseguendo un numero di iterazioni pari al grado del nodo).
- Moltiplicare i nodi per il grado massimo porterebbe a una stima errata di $O(n \cdot m)$.
- Poiché la somma dei gradi di tutti i vertici corrisponde a due volte il numero totale degli archi ($2m$), la sommatoria dei passaggi fornisce la complessità corretta: $O(n + m)$.

### Caso 2: Si fa la somma, ma il costo rimane quadratico (es. Selection Sort e Insertion Sort)

Se il ciclo interno dipende dall’indice esterno crescendo o decrescendo linearmente ad ogni passo, la sommatoria dei costi determina una complessità quadratica.

Esempio del **Selection Sort**:
- Il ciclo esterno scorre l’array per $n-1$ volte.
- Il ciclo interno cerca il minimo negli elementi rimanenti, effettuando $n-i$ passi.
- Il costo si calcola sommando le iterazioni del ciclo interno: $(n-1) + (n-2) + \dots + 1$.
- Il risultato di questa somma (la serie di Gauss) equivale asintoticamente a $\Theta(n^2)$.

Lo stesso principio si applica all’**Insertion Sort**: il ciclo interno esegue $i-1$ iterazioni. Sommandole su tutti i passi ($\sum_{i=2}^{n} i-1$), si ottiene nuovamente $\Theta(n^2)$.

### In sintesi

Quando il ciclo interno dipende da quello esterno, occorre impostare la sommatoria delle operazioni effettuate a ciascun passo. Se le operazioni interne condividono una risorsa globale limitata (come gli archi visitati in un grafo), la complessità totale risulterà inferiore al prodotto dei limiti dei cicli; se invece le iterazioni formano una progressione aritmetica, il costo complessivo sarà quadratico.