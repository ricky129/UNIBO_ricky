[[UNIBO_ricky/primo_anno/Algoritmi/Appunti/Algoritmi e strutture dati|← Algoritmi e strutture dati]]

# Esplorazione

## BFS

Calcolare i cammini di lunghezza minima da una singola sorgente, in reti prive di costi, e.g., minor numero di mosse necessarie per muovere una pedina su un tabellone di gioco da una casella iniziale a una destinazione.

## Calcolo della distanza in un grafo non pesato

```java
Algorithm: CamminoDistanzaMinima(Graph G, Vertex s, Vertex t) {

	for (v : V) {
		v.dist = ∞
		v.parent = null
	}
	
	s.dist = 0
	q.enqueue(s)
	
	while (!q.isEmpty()) {
		u = q.dequeue()
		
		for (v : u.adjacents()) {
			if (v.dist == ∞) {
				v.dist = u.dist + 1
				v.parent = u
				q.enqueue(v)
				
				if (v == t) {
					printpath(s, t)
					return v.dist
				}
			}
		}
	}
	
	print("nodo non raggiungibile")
	return ∞
		
	procedure printpath(Vertex s, Vertex t) {
		if (t != s)
			printpath(s, t.parent)
		print(t)
	}
}
```

## DFS

Esplorare l'intero grafo spingendosi il più lontano possibile prima di tornare indietro. Questa procedura si applica per calcolare l'ordinamento topologico nei grafi aciclici orientati, per individuare la presenza di cicli e per trovare le componenti fortemente connesse.

```jsx
algoritmo DFS(Grafo G){

	for (u : V) {
	  u.mark = white
	  u.parent = null
	}
	for (u : V)
		if (u.mark == white)
		  DFS-visit(u)
}

algoritmo DFS-visit(vertice u){
  u.mark = gray
  time++
  u.dt = time
  for (v : u.adjacents)
	  if (v.mark == white) {
	    v.parent = u
	    DFS-visit(v)
	  }
  "visita il vertice u"
  time++
  u.ft = time
  u.mark = black
}
```

## Kruskal $O(m\space log\space n )$

Calcola l'albero di copertura minimo ed è indicato per valutare i collegamenti a livello globale in ordine di costo. Tra le applicazioni pratiche rientrano la minimizzazione dei carri armati persi durante lo spostamento delle truppe nel gioco Risiko, e la ricerca della struttura ottimale per diffondere un messaggio tramite passaparola tra un gruppo di persone.

```java
Algorithm Kruskal-MST(Graph G)

  for (i = 1 to G.numNodi())
	  UF.makeSet(i)

  sort(E, w) // ordina gli archi in ordine non decrescente di peso w

  for ({u, v} : E) {
    Tu = UF.find(u)
    Tv = UF.find(v)
    if (Tu != Tv) {
      T = T U {u, v}
      UF.union(Tu, Tv)
    }
  }

  return T
```

## Prim $O(m\space log\space n )$

Preferibile a Kruskal nei grafi completi.

```java
Algorithm Prim-MST(Graph G, Vertex s)
  for (v : V) {
    v.dist = ∞
    v.parent = null
    v.inMST = false
  }

  s.dist = 0
  Q.enqueue(s, s.dist)

  while (!Q.isEmpty()) {
    u = Q.popMin()
    u.inMST = true

    for (v : u.adjacents()) {
		  if (!v.inMST) {
		    if (w(u,v) < v.dist) {
		      if (v.dist == ∞)
		        Q.insert(v, w(u,v))
		      else
		        Q.decreaseKey(v, w(u,v))
		      v.dist = w(u,v)
		      v.parent = u
		    }
		  }
		}
	}
```

# Cammini minimi

## Bellman-Ford $\Theta(n\times m)$

Si utilizza per la ricerca dei cammini minimi in presenza di archi con pesi negativi. Il suo impiego pratico principale consiste nel verificare se all'interno della rete esista un ciclo di costo negativo, una condizione che rende matematicamente impossibile definire un cammino di costo minimo valido.

- Data una unica sorgente $s$, mantiene una stima $D_{sv}\geq d_{sv}$ della lunghezza del cammino di costo minimo tra $s$ e un dato nodo $v$;
- al termine dell’algoritmo le approssimazioni saranno precise, quindi $D_{sv} = d_{sv}$, se il grafo non contiene cicli di costo negativo;
- all’inizio pone $D_{ss} = 0, D_{sv}=\infty \space \forall v \neq s$.

## Rilassamenti

- Poi esegue **rilassamenti** migliorando le approssimazioni:

$$
\text{if }(D_{su}+w(u,v)<D_{sv})\text{ then }D_{sv}=D_{su}+w(u,v)
$$

L'algoritmo Bellman-Ford esegue delle iterazioni e a ogni iterazione considera tutti i possibili archi (u,v).

<aside>
💡

**Teorema**: dopo $k$ iterazioni, $D_{sv}\leq$ del costo minimo tra tutti i cammini di lunghezza al più $k$ da $s$ a $v$.

</aside>

## Codice e costi

```java
public double[] bellmanFord(Graph G, int s) {
    
    // Inizializzazione: O(n)
    for (int v = 1; v <= n; v++) {
      D[v] = Double.POSITIVE_INFINITY;
      pred[v] = -1;
    }
    
    D[s] = 0;
    
    // Ciclo esterno eseguito n-1 volte: O(n)
    // Ciclo interno per ogni arco (E=m): O(m)
    // Totale relax: O(n * m)
    for (int i = 1; i <= n - 1; i++)
      for (Edge (u,v) : E)
        if (D[u] + w(u,v) < D[v]) {
          D[v] = D[u] + w(u,v);
          pred[v] = u;
		}
    
    // Verifica cicli negativi: O(m)
    for (Edge (u,v) : E)
      if (D[u] + w(u,v) < D[v])
        throw new RuntimeException("Il grafo contiene cicli negativi");
    
    // Complessità totale: O(n * m)
    return D;
}
```

Il ciclo `foreach` scorre effettivamente tutti gli archi dell'insieme $E$ una volta sola, ma eseguire questa operazione una singola volta non è sufficiente per calcolare i cammini minimi definitivi per l'intero grafo.

Il motivo per cui questo blocco è racchiuso in un ciclo esterno che si ripete $n-1$ volte, dove $n$ è il numero dei vertici, risiede nel modo in cui l'algoritmo costruisce le soluzioni passo dopo passo.

Quando il codice esegue il `foreach` per la prima volta, la condizione di rilassamento ha successo solo per gli archi diretti che partono dal nodo sorgente, dato che tutti gli altri nodi hanno ancora una distanza provvisoria impostata a infinito. Al termine di questo primo ciclo, l'algoritmo ha quindi individuato solo i cammini minimi composti da un singolo arco.

Per propagare queste nuove informazioni ai nodi più lontani, il codice deve rileggere di nuovo tutti gli archi. Alla seconda iterazione del ciclo esterno, il `foreach` analizza nuovamente tutto l'insieme $E$ e questa volta sfrutta i costi aggiornati nel giro precedente per scoprire i cammini minimi formati da al massimo 2 archi.

C'è un teorema alla base di questo meccanismo: dopo $k$ iterazioni, il valore stimato della distanza risulta minore o uguale al costo minimo tra tutti i cammini di lunghezza al più $k$ archi. Poiché in un grafo senza cicli negativi la strada più lunga senza ripetere nodi può contenere al massimo $n-1$ archi, ripetere la lettura completa di $E$ esattamente $n-1$ volte garantisce di aver costruito e propagato correttamente i cammini di costo minimo verso qualsiasi destinazione.

## Immagini

int n = G.numNodi();
double[][] D = new double[n + 1][n + 1];

![image.png](Grafi/image.png)

![image.png](Grafi/image%201.png)

Il costo per raggiungere h è sceso a -7 perché alla seconda iterazione è stato trovato un nuovo percorso più veloce, ovvero a→b→h.

## Dijkstra $O(m\space log\space n )$

Si applica per trovare il percorso meno costoso in grafi pesati che presentano esclusivamente costi non negativi. Un esempio d'uso richiede di ricavare il tragitto più economico per viaggiare tra due città sommando il costo del carburante ai pedaggi stradali. Un altro scenario pratico calcola l'attivazione ottimale di un impianto di irrigazione, cercando quale rubinetto permetta all'acqua di raggiungere una specifica pianta nel minor tempo possibile.

- Più efficiente di Bellman-Ford nel caso in cui tutti gli archi abbiano costo non negativo;
- sia $T$ una parte dell’albero dei cammini di costo minimo radicato in $s$, rappresenta porzioni di cammini di costo minimo che partono da $s$.
- Durante l'esecuzione, $T$ rappresenta le porzioni di cammini di costo minimo che partono da $s$ e che sono già state calcolate e confermate. L'algoritmo procede espandendo questo albero un passo alla volta. Ad ogni iterazione osserva i confini di $T$ e cerca un arco che colleghi un nodo $u$ appartenente a $T$ a un nodo $v$ non ancora incluso in $T$. Tra tutti i possibili collegamenti verso l'esterno, Dijkstra seleziona rigorosamente l'arco che minimizza la quantità $d_{su} +w(u,v)$, ovvero la somma della distanza minima già nota per arrivare a $u$ e il peso dell'arco per fare l'ultimo salto verso $v$
- Dijkstra visita i nodi in ordine di distanza non decrescente, quindi è possibile interrompere l’esercuzione appena si trova il cammino minimo per il tipo di nodo che si sta cercando, in maniera efficiente.

## Coda

Ogni volta che viene esplorato un nuovo nodo, la coda viene aggiornata in questo modo:

- **Prima scoperta:** Se un nodo adiacente *v* non è mai stato incontrato prima d'ora, ovvero la sua distanza registrata è ancora a infinito, **`D[v] == ∞`**, l'algoritmo calcola la nuova distanza e lo **inserisce fisicamente per la prima volta** nella coda tramite l'operazione **`insert(v, D[v])`**.
- **Miglioramento di un percorso:** Se il nodo adiacente *v* è stato già scoperto in precedenza e si trova già all'interno della coda, **non viene accodato un duplicato**. L'algoritmo controlla se la nuova strada, passando da *u,* sia più conveniente. Se lo è, si limita ad"abbassare il valore della distanza di quel nodo già in attesa, usando una speciale operazione chiamata **`decreaseKey(v, nuovo_costo)`**. Questo farà salire il nodo *v* verso la cima della coda.
- **Peggioramento:** Se il nuovo percorso per arrivare all'adiacente costa di più o uguale rispetto alla distanza già stimata, l'algoritmo non fa assolutamente nulla e lascia la coda intatta.
- **Nodi definitivi:** una volta che un nodo è stato estratto dalla cima della coda tramite **`deleteMin()`**, il suo costo è considerato definitivo. Quel nodo **non verrà mai più reinserito nella coda**, anche se dovesse riapparire esplorando le adiacenze di vertici futuri.

## Percorso

Una volta ottenuta la distanza per raggiungere un nodo, deve segnarsi anche il percorso:

**1. Il salvataggio durante l'algoritmo** Nel momento esatto in cui l'algoritmo esegue il rilassamento e scopre che conviene raggiungere il nodo *v* passando dal nodo *u*, aggiorna due strutture dati in contemporanea:

- Aggiorna la distanza: **`D[v] = D[u] + w(u,v)`**
- **Salva il predecessore:** **`pred[v] = u`**

In pratica, dicendo **`pred[v] = u`**, l'algoritmo sta memorizzando un'informazione preziosissima: *"Qualunque sia la strada per arrivare fin qui partendo dalla sorgente, l'ultimissimo passo per arrivare a v in modo ottimale lo devi fare partendo da u"*.

**2. La ricostruzione del percorso a ritroso** Alla fine dell'esecuzione del codice, tu avrai un array di "padri" completamente compilato. Se vuoi stampare a schermo l'intero percorso dalla sorgente *s* alla tua destinazione finale, non devi fare altro che **leggere l'array a ritroso** (spesso implementato tramite una funzione ricorsiva o un ciclo chiamata **`PRINT-PATH`**).

Immagina di voler arrivare al nodo **`D`**:

1. Guardi **`pred[D]`** e scopri che vale **`E`**, quindi l'ultimo salto è E → D.
2. Ora guardi **`pred[E]`** e scopri che vale **`C`**, il salto prima era C → E.
3. Guardi **`pred[C]`** e scopri che è la tua sorgente **`A`**.
4. Il percorso ottimo completo è ricostruito: A → C → E → D.

**3. La nascita dell'Albero**: l'insieme di tutti questi puntatori al nodo "padre" (**`pred`**) uniti insieme va a formare strutturalmente **l'albero dei cammini di costo minimo** radicato nel nodo sorgente di cui avevamo parlato nei messaggi precedenti. Ogni nodo punta verso l'alto al suo genitore, fino a risalire alla radice.

## Codice e costi

```java
public double[] dijkstra(Graph G, int s) {

  // Inizializzazione: O(n)
  for (int v = 1; v <= n; v++) {
    D[v] = Double.POSITIVE_INFINITY;
    pred[v] = -1;
  }

  D[s] = 0;
  Q.add(s, D[s]); // O(log n)

  // Estrarre il minimo n volte: O(n log n)
  while (!Q.isEmpty()) {
	  u = Q.PopMin(); // O(log n)
	
	  for (Edge v : G.getAdiacenti(u)) {
	    double nuovoCosto = D[u] + w(u,v);
	    
	    if (nuovoCosto < D[v]) {
		    if (D[v] == Double.POSITIVE_INFINITY)
          Q.insert(v, nuovoCosto); // O(log n)
        else
          Q.decreaseKey(v, nuovoCosto); // O(log n)
        
        D[v] = nuovoCosto;
        pred[v] = u;
	    }
		}
  }
  // Totale: O((n + m) log n) = O(m log n)
  return D;
}
```

## Immagini

![image.png](Grafi/image%202.png)

![image.png](Grafi/image%203.png)

## Floyd e Warshall $O(n^3)$

Permette di calcolare contemporaneamente i cammini minimi tra tutte le possibili coppie di vertici presenti nel grafo. Una sua applicazione pratica richiede di trovare il percorso più breve per spostarsi da un gruppo di nodi sorgente a un gruppo di nodi destinazione, un problema che l'algoritmo risolve elaborando l'intera matrice delle distanze per poi selezionare la singola combinazione meno costosa tra i due insiemi.

- Si può applicare a grafi orientati con costi arbitrari, anche negativi, purché non ci siano cicli negativi;
- basato sulla programmazione dinamica;
- sia $D_{xy}^k$ la distanza minima dal nodo $x$ al nodo $y$, nell'ipotesi in cui gli eventuali nodi intermedi possano appartenere esclusivamente all'insieme $\{1, … ,k\}$;
- la soluzione al nostro problema è $D_{xy}^ n$ per ogni coppia di nodi $x$ e $y$.

Per andare da $x$ a $y$ usando solo nodi intermedi posso o non passare dal nodo $k$ o passarci. Quindi:

$$
D_{xy}^{k} = \min \{ D_{xy}^{k-1}, D_{xk}^{k-1} + D_{ky}^{k-1} \}
$$

## Codice e costi

```java
public double[][] floydWarshall(Graph G) {

  // Inizializzazione: O(n^2)
  for (int x = 1; x <= n; x++) {
    for (int y = 1; y <= n; y++) {
      if (x == y)
	      D[x][y] = 0;
      else if ((x, y) != null)
	      D[x][y] = w(x, y);
      else D[x][y] = Double.POSITIVE_INFINITY;
    }
  }

  // Triplo ciclo annidato: O(n^3)
  for (int k = 1; k <= n; k++) {
    for (int x = 1; x <= n; x++) {
      for (int y = 1; y <= n; y++) {
        if (D[x][k] + D[k][y] < D[x][y])
          D[x][y] = D[x][k] + D[k][y];
      }
    }
  }
  // Verifica cicli negativi: O(n)
	for (int x = 1; x <= n; x++) {
    if (D[x][x] < 0)
      throw new RuntimeException("Il grafo contiene cicli negativi");
	}
  // Totale: O(n^3)
  return D;
}
```

## Immagini

![image.png](Grafi/147778c9-0bce-47ec-baa8-2ba7caaba8bd.png)

![image.png](Grafi/773b1e0a-6e3c-4a3d-b4f6-157a072456a0.png)

![image.png](Grafi/image%204.png)

# Riassunto

![image.png](Grafi/image%205.png)

| Algoritmo | Metodo | Costo | Caso d'uso |
| --- | --- | --- | --- |
| **BFS** | white gray black | $O(n + m)$ | Cammini minimi su grafi non pesati; es. minor numero di mosse in un tabellone. |
| **DFS** | dist | $O(n + m)$ | Ordinamento topologico, rilevamento cicli, componenti fortemente connesse. |
| **Kruskal** | Union-Find | $O(m\space \log n)$ | MST, valutazione collegamenti globali per costo; es. minimizzare perdite spostando truppe (Risiko), reti di comunicazione ottimali. |
| **Prim** | dist, inMST | $O(m\space \log n)$ | Preferibile a Kruskal su grafi completi. |
| **Bellman-Ford** | D[], pred[] | $\Theta(n \times m)$ | Cammini minimi da singola sorgente con pesi anche negativi; verifica cicli di costo negativo; contare i vertici entro una certa distanza dalla sorgente in reti con pesi negativi; trovare e stampare il ciclo di costo minimo che contiene obbligatoriamente un vertice dato più efficientemente di Floyd-Warshall. |
| **Dijkstra** | D[], pred[], queue | $O(m\space \log n)$ | Cammini minimi da singola sorgente con pesi positivi; es. tragitto più economico tra città, attivazione ottimale di un impianto di irrigazione. |
| **Floyd-Warshall** | D[x][k] | $O(n³)$ | Cammini minimi tra tutte le coppie di vertici, anche con pesi negativi (no cicli negativi); es. percorso più breve tra un gruppo di sorgenti e un gruppo di destinazioni. |