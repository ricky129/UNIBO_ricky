[[UNIBO_ricky/primo_anno/Algoritmi/Appunti/Algoritmi e strutture dati|← Algoritmi e strutture dati]]

# complessità notevoli

Analizzando direttamente i testi d’esame e le relative soluzioni (dal 2023 al 2026), emerge chiaramente che non tutte le complessità teoriche vengono testate con la stessa frequenza. Le richieste d’esame si concentrano su **specifiche applicazioni e confronti pratici**.

Di seguito vengono riassunte le principali complessità e le loro applicazioni pratiche:

### 1. Il Master Theorem e il calcolo dei cicli (Esercizio 1 fisso)

Per calcolare la complessità di una funzione ricorsiva o iterativa, occorre conoscere:
* **Master Theorem:** Saper ricavare $\alpha = \log_b a$ e confrontarlo con $\beta$ per trovare il costo della chiamata ricorsiva pura.
* **Sommatorie notevoli nei cicli:** Spesso la funzione ricorsiva è inserita in un ciclo `for` o `while`. Devi sapere a memoria che:
* $\sum_{i=1}^n i = \Theta(n^2)$
* $\sum_{i=1}^n \log i = \Theta(\log n!) = \Theta(n \log n)$
* Se un ciclo `while` raddoppia l’indice ad ogni passo (`i = i * 2`), o dimezzza l’input (`n = n / 2`) costa $\Theta(\log n)$.

### 2. Confronto tra Algoritmi di Ordinamento

Nella scelta dell’algoritmo di ordinamento più efficiente si valutano i vincoli specifici sull’array:
* **InsertionSort vs MergeSort:** Ad esempio, per un array *“k-disordinato”*. Nel caso pessimo generale InsertionSort è $O(n^2)$ e MergeSort $O(n \log n)$, ma se gli elementi fuori posto $k$ sono $O(1)$ (costanti) o $O(\log n)$, InsertionSort diventa lineare $O(n)$ o $O(n \log n)$ ed è preferibile o equivalente.
* **CountingSort vs MergeSort:** Per un array con valori compresi in un range $[1, k]$, il costo varia in base a $k$:
* Se $k = O(n)$ o $k = O(\log n)$, il CountingSort costa $\Theta(n)$ ed è il migliore.
* Se $k = \Theta(n^2)$, il CountingSort degenera a $\Theta(n^2)$, quindi il MergeSort $\Theta(n \log n)$ è la scelta corretta.

### 3. Costo dei problemi di Progettazione sui Grafi

Nel calcolo e nella giustificazione della complessità per gli algoritmi su grafi si utilizzano le seguenti relazioni:
* **BFS e DFS:** Costano **$O(n + m)$** (oppure $O(|V| + |E|)$) assumendo l’uso di liste di adiacenza. Si utilizza per la ricerca di cammini minimi (senza pesi), cicli, componenti connesse o per l’ordinamento topologico.
* **Dijkstra:** Costa **$O(m \log n)$** (se usi una MinPriorityQueue). Si utilizza per la ricerca di cammini minimi su grafi pesati senza pesi negativi.
* **Bellman-Ford:** Costa **$O(n \times m)$**. Si utilizza in presenza di pesi negativi o per rilevare la presenza di cicli negativi.
* **Floyd-Warshall:** Costa **$O(n^3)$**. Si utilizza per calcolare i cammini minimi tra tutte le coppie di nodi.
* **Kruskal / Prim (MST):** Costano **$O(m \log n)$**. Si utilizzano per il calcolo del Minimum Spanning Tree (MST).

### 4. Costo della Programmazione Dinamica

Per algoritmi di programmazione dinamica (es. problema dello zaino, resto, ecc.), la complessità temporale e spaziale è determinata dalla dimensione della tabella utilizzata per memorizzare i sottoproblemi:
* Se costruisci una matrice $n \times K$, il costo di riempimento (e quindi dell’algoritmo) è **$\Theta(n \times K)$** in tempo e spazio.

### 5. Costo delle operazioni in Hash e Alberi

La scelta tra diverse strutture dati di supporto (es. tabelle hash, alberi AVL, BST) influisce sulla complessità complessiva:
* **Tabelle Hash:** Devi sapere che la ricerca (`SEARCH`) e l’inserimento (`INSERT`) costano **$O(1)$** nel caso medio. Ad esempio, l’uso di una tabella hash per contare le frequenze richiede tempo $O(n)$ totale, contro il tempo $O(n \log n)$ richiesto da MergeSort.
* **Alberi AVL vs BST:** Il costo per effettuare $n$ ricerche su un albero AVL è pari a $\Theta(n \log n)$ garantito, mentre su un BST non bilanciato nel caso pessimo può degenerare a $\Theta(n^2)$.

In sintesi, per l’ottimizzazione degli algoritmi è fondamentale considerare: la complessità sui grafi ($O(n+m)$ per BFS/DFS, $O(m \log n)$ per Dijkstra/Kruskal), le dimensioni delle matrici per la programmazione dinamica e l’uso di tabelle hash per ridurre a $O(1)$ i tempi medi di ricerca.