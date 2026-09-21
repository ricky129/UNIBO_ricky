[[UNIBO_ricky/primo_anno/Algoritmi/Appunti/Algoritmi e strutture dati|← Algoritmi e strutture dati]]

# DFS: Liste vs Matrici di adiacenza

Il motivo di questa profonda differenza di costo risiede nel modo in cui le due strutture dati (liste e matrici) permettono all’algoritmo di rispondere alla domanda fondamentale della visita in profondità (DFS): ***“Quali sono i nodi adiacenti al nodo $u$ che sto esplorando in questo momento?”***

In tutti gli pseudo-codici delle visite sui grafi (sia DFS che BFS), la visita di un singolo nodo $u$ prevede sempre l’esecuzione di un ciclo interno che scorre i suoi vicini, tipicamente scritto come `for w in u.adjacents do`. La complessità totale dipende da quanto costa eseguire questo ciclo per tutti i nodi.

Analizziamo i due casi:

### 1. Costo con Liste di Adiacenze: $O(n+m)$

Una lista di adiacenza è strutturata in modo tale che ogni nodo $u$ abbia una sua lista concatenata contenente *esclusivamente* i nodi a cui è direttamente collegato tramite un arco.
* L’algoritmo DFS utilizza un marcatore (es. colore o campo booleano `visited`) per assicurarsi che la procedura `DFS-visit` venga chiamata **esattamente una volta per ogni nodo**. Questo lavoro di base sui vertici ha un costo di **$O(n)$**.
* Quando sei dentro `DFS-visit(u)`, il ciclo scorre la lista di adiacenza di $u$. Quanto è lunga questa lista? Esattamente pari al numero di archi collegati a $u$.
* Poiché ogni nodo viene visitato una sola volta, **durante l’intera esecuzione dell’algoritmo ogni lista di adiacenza verrà percorsa una sola volta**.
* Se sommiamo la lunghezza di tutte le liste di adiacenza del grafo, stiamo di fatto contando tutti gli archi esistenti. Il ciclo for interno farà quindi globalmente un numero di iterazioni proporzionale al totale degli archi $m$ (o $2m$ nei grafi non orientati). Questo dà un costo di **$O(m)$**.
* Sommando la visita dei vertici e l’esplorazione degli archi otteniamo il costo lineare **$O(n + m)$**. Il costo ottimo di una visita $O(n+m)$ si ottiene assumendo l’implementazione del grafo tramite liste di adiacenza.

### 2. Costo con Matrice di Adiacenze: $O(n^2)$

Una matrice di adiacenza, invece, modella il grafo come una griglia quadrata $n \times n$. La riga $u$ e colonna $v$ contiene $1$ se l’arco esiste, e $0$ se non esiste.
* Anche qui, `DFS-visit` viene chiamata in totale $n$ volte (una per ogni nodo).
* Il problema sorge quando l’algoritmo deve calcolare `u.adjacents`. Per scoprire chi sono i vicini del nodo $u$, l’algoritmo **deve obbligatoriamente ispezionare l’intera riga $u$ della matrice**, dall’indice $1$ fino all’indice $n$.
* Questa scansione della riga richiede sempre un tempo di **$O(n)$**, anche se il nodo non ha alcun arco uscente! L’algoritmo perde tempo a ispezionare i “buchi vuoti” della matrice per verificare l’assenza di collegamenti.
* Poiché per ognuno degli $n$ nodi invocati dobbiamo scorrere una riga di $n$ elementi, il numero di passi compiuti sarà inesorabilmente $n \times n$, portando a un costo complessivo pari a **$O(n^2)$**.

**In sintesi:** Le liste di adiacenza sono “intelligenti” e ti permettono di compiere sforzo computazionale solo per gli archi che **esistono per davvero** ($m$). Le matrici, per la loro rigidità, ti obbligano a valutare esplicitamente ogni possibile coppia di nodi, facendoti fare sempre $n^2$ verifiche.