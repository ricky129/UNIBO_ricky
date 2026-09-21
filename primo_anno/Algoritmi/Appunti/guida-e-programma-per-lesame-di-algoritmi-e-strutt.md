[[UNIBO_ricky/primo_anno/Algoritmi/Appunti/Algoritmi e strutture dati|← Algoritmi e strutture dati]]

# Guida e Programma per l’Esame di Algoritmi e Strutture Dati

Di seguito viene riportata una guida strutturata dei principali argomenti del corso di Algoritmi e Strutture Dati.

### 1. Analisi della Complessità e Notazione Asintotica

L’analisi della complessità è fondamentale per valutare l’efficienza degli algoritmi.
- **Concetti teorici**: Comprendere a fondo le notazioni asintotiche limite superiore $O$, limite inferiore $\Omega$, e ordine esatto $\Theta$.
- **Equazioni di ricorrenza**: Estrarre l’equazione di ricorrenza $T(n)$ dal codice di funzioni ricorsive o iterative.
- **Metodi risolutivi**:
- **Master Theorem**: Da applicare quando l’equazione è nella forma $T(n) = aT(n/b) + f(n)$.
- **Metodo dell’iterazione (o sostituzione)**: Fondamentale quando il Master Theorem non è applicabile (es. $T(n) = T(n-1) + n$) o per espandere le sommatorie dei cicli `for` annidati.

### 2. Strutture Dati Elementari e Avanzate

- **Array, Liste, Pile e Code**: Costi delle operazioni base (ricerca, inserimento, rimozione).
- **Alberi Binari e Alberi di Ricerca (BST)**: Visite in profondità (DFS: pre-ordine, in-ordine, post-ordine) e in ampiezza (BFS). Operazioni di inserimento e calcolo di altezze e nodi.
- **Alberi AVL**: Ribilanciamento dell’albero tramite rotazioni singole o doppie in seguito a inserimenti o cancellazioni.
- **Heap e Code con Priorità**: Max-heap e Min-heap, operazione di `heapify`, `fixHeap`, `insert` e `deleteMax`. Implementazione tramite array.
- **Tabelle Hash**: Funzioni di hash, gestione delle collisioni tramite concatenamento (liste di trabocco) o indirizzamento aperto (ispezione lineare, quadratica, doppio hashing).

### 3. Algoritmi di Ordinamento (Sorting)

- **Algoritmi basati su confronti**: InsertionSort, SelectionSort, MergeSort, QuickSort. Costo ottimo, medio e pessimo.
- **Algoritmi lineari**: CountingSort e RadixSort.
- **Scelta dell’algoritmo di ordinamento**: Valutazione dell’algoritmo più idoneo in base alle caratteristiche specifiche dell’input (es. array parzialmente ordinato o con range di valori limitato).

### 4. Tecniche Algoritmiche (Progettazione)

- **Divide et Impera**: Suddivisione del problema in sottoproblemi, risoluzione ricorsiva e ricombinazione dei risultati (es. ricerca binaria modificata).
- **Programmazione Dinamica (DP)**: Risoluzione di problemi di ottimizzazione (es. problema dello zaino, resto di monete, sottosequenza comune più lunga) definendo la relazione di ricorrenza.
- **Algoritmi Greedy**: Scelte localmente ottime ad ogni passo per giungere a una soluzione globale (es. codifica di Huffman).

### 5. Algoritmi su Grafi

- **Rappresentazioni**: Matrici di adiacenza vs liste di adiacenza.
- **Visite**: Ricerca in Ampiezza (BFS) per cammini minimi su grafi non pesati, e Ricerca in Profondità (DFS) usata per rilevare cicli o componenti connesse.
- **Cammini minimi pesati**: Algoritmo di Dijkstra, Algoritmo di Bellman-Ford e Algoritmo di Floyd-Warshall.
- **Minimum Spanning Tree (MST)**: Algoritmi di Kruskal e Prim.