[[UNIBO_ricky/primo_anno/Algoritmi/Appunti/Algoritmi e strutture dati|← Algoritmi e strutture dati]]

Un albero è **ordinato** se i figli di ogni nodo sono ordinati. Un albero è **radicato** se uno dei suoi nodi è identificato come **radice**. Un albero binario è un **albero ordinato**. Per convenzione, un albero vuoto ha altezza -1. Il **grado** di un nodo è il numero dei suoi figli. Un albero binario è **completo** se ogni nodo intermedio ha due figli. Un albero binario è **perfetto** se è completo e se tutte le foglie sono alla stessa profondità. Ogni albero non-vuoto con n nodi ha esattamente n-1 archi. Possiamo usare tale proprietà per dimostrare che una struttura dati **non** è un albero, ma non che **è** un albero.

# Algoritmi di visita $\Theta(n)$

## Visita in profondità

La ricerca va in profondità il più possibile prima di visitare il nodo successivo nello stesso livello. 

### Pre-ordine

```java
function PREORDER(Node T){
	if (T != NULL){
		VISIT(T);
		PREORDER(T.left);
		PREORDER(T.right);
	}
}
```

![image.png](Alberi%20Binari/image.png)

a b d e c f g

### Post-ordine

```java
function POSTORDER(Node T){
	if (T != NULL){
		POSTORDER(T.left);
		POSTORDER(T.right);
		VISIT(T);
	}
}
```

![image.png](Alberi%20Binari/image.png)

d e b f g c a

### In-ordine

```java
function INORDER(Node T){
	if (T != NULL){
		INORDER(T.left);
		VISIT(T);
		INORDER(T.right);
	}
}
```

![image.png](Alberi%20Binari/image.png)

d b e a f c g

## Visita in ampiezza

```java
function BFS(Tree T){
	Q = queue();
	if (T.root != NULL)
		ENQUEUE(Q,T.root);
	while (Q.size != 0){
		x = DEQUEUE(Q); // a|b|
		VISIT(T)
		if (x.left != NULL)
			ENQUEUE(Q,x.left); // b|e|
		if (x.right != NULL)
			ENQUEUE(Q,x.right); // c|d|
	}
}
```

![image.png](Alberi%20Binari/image.png)

a b c d e f g

Viene visitato prima il sinistro poi il destro perché la coda è FIFO.

## Countnodes

```java
function int COUNTNODES(Node T){
	if (T == NULL)
		return 0;
	else
		return 1+COUNTNODES(T.left)+COUNTNODES(T.right);
	}
```

Viene usata una visita post ordine.

Per fare in modo che COUNTNODES sia $O(1)$ si può aggiungere un campo `T.totnodes` ad ogni nodo.

# Alberi binari di ricerca

- Proprietà di ordinamento dei **BST**:
tutte le chiavi nel sottoalbero sinistro di $v$ sono $≤ v .key$ e tutte le chiavi nel sottoalbero destro di $v$ sono $≥ v .key$.
- **Data una chiave k, con un BST è possibile inserire rimuovere e cercare nodi in tempo** $O(h)$.
- Non c'è una regola unica che obbliga un nodo a essere strettamente maggiore o minore di tutti i suoi antenati.

## Search $\Theta(h)$

![image.png](Alberi%20Binari/image%201.png)

Esplora l’albero sinistro o destro in base al valore del nodo corrente e il valore del nodo che si sta cercando.

## Insert $\Theta(h)$

Inserisce in $T$ (e ritorna) un nodo $(k, d)$.

![image.png](Alberi%20Binari/image%202.png)

`SEARCH()` per trovare la posizione giusta, quando ho raggiunto il caso in cui c’è una posizione libera a destra o a sinistra del nodo corrente, ri-controllo se il nodo da inserire è maggiore o minore del padre del nodo vuoto, e inserisco il mio nodo. C’è bisogno di rifare il controllo perché una volta usciti dal while non si sa più se curr è diventato NULL perché è andato a sinistra o a destra; bisogna usare prev che gli sta sempre un passo indietro.

## Predecessor $\Theta(h)$

![image.png](Alberi%20Binari/image%203.png)

![image.png](Alberi%20Binari/image%204.png)

Poiché nel Caso 2 il sottoalbero sinistro non c'è, le chiavi minori di $v$ devono trovarsi necessariamente "più in alto" nella gerarchia dell'albero, ovvero tra i suoi antenati. La definizione esatta stabilisce che il predecessore è il **primo antenato** $u$ **tale che** $v$ **si trovi all'interno del sottoalbero destro di** $u$.

1. Inizializza un puntatore al padre del nodo corrente: **`P = T.parent`**.
2. Avvia un ciclo **`while`** che continua a salire verso la radice finché sono vere due condizioni: **`P != NIL`** (non siamo arrivati in cima) e **T == P.left**.
3. La condizione **T == P.left** è il cuore logico del Caso 2. Significa: *"Finché il nodo attuale è il figlio sinistro del suo genitore, continua a salire"*. Se saliamo partendo da un figlio sinistro, sappiamo che il genitore ha una chiave più grande della nostra, quindi non può essere il predecessore. Di conseguenza, aggiorniamo i puntatori (**`T = P`** e **`P = P.parent`**) per salire di un altro livello.
4. Il ciclo si interrompe appena la condizione **`T == P.left`** diventa falsa, ovvero **appena facciamo il primo passo di risalita partendo da un figlio destro** verso il suo genitore.
5. Quel genitore **`P`** appena trovato è il nostro predecessore, e la funzione termina con **`return P`**.

## Delete $\Theta(h)$

![image.png](Alberi%20Binari/image%205.png)

![image.png](Alberi%20Binari/image%206.png)

Nel Caso 3 della `DELETE`, il nodo $v$ da eliminare ha due figli. In questa configurazione, il predecessore $u$ si trova sempre nel suo sottoalbero sinistro (nello specifico, è il nodo con la chiave massima tra quelli a sinistra). Per la proprietà di ordinamento fondamentale dei BST, **tutte le chiavi nel sottoalbero sinistro di un nodo sono** $≤$ **della chiave del nodo, e tutte le chiavi nel sottoalbero destro sono** $≥$ **della chiave del nodo**. Da questo deriva una certezza assoluta: poiché il predecessore $u$ proviene dal sottoalbero sinistro, esso è sicuramente $≤ v.key$. Poiché l’intero sottoalbero destro è $≥ v.key$, per la proprietà transitiva **il predecessore sarà sempre e garantitamente minore (o uguale) di qualsiasi nodo presente a destra**. Allo stesso tempo, essendo il *massimo* della parte sinistra, è $≥$ di tutti i nodi che gli stavano sotto. Ecco perché sostituire $v$ con $u$ rispetta i vincoli di entrambi i lati.

Se tu decidessi di usare il successore (che è il nodo *minimo* del sottoalbero *destro*), funzionerebbe alla perfezione:

- Venendo dal lato destro, il successore sarebbe sicuramente ≥ di tutto il sottoalbero sinistro.
- Essendo il *minimo* del lato destro, sarebbe sicuramente ≤ di tutti i restanti nodi del sottoalbero destro.

Di conseguenza, **utilizzare il successore è un approccio completamente valido ed equivalente**. L'algoritmo del successore è l'esatto simmetrico di quello del predecessore.

## Disconnect $O(1)$

![image.png](Alberi%20Binari/image%207.png)

1. **Individuazione dei nodi coinvolti:** Salva in una variabile **`p`** il padre del nodo da eliminare (**`v.parent`**). Successivamente, individua chi è l'unico figlio **`c`** del nodo da rimuovere: se non c'è il figlio destro, **`c`** sarà il figlio sinistro, altrimenti sarà il destro. Se **`v`** è una foglia, **`c`** sarà semplicemente **`NIL`**.
2. **Bypass del nodo v:** A questo punto, l'obiettivo è collegare direttamente il padre **`p`** al nipote **`c`**, saltando **`v`**.
    - Se **`v`** era la radice dell'albero (cioè **`p == NIL`**), la nuova radice dell'albero diventa direttamente **`c`**.
    - Altrimenti, l'algoritmo controlla se **`v`** era il figlio sinistro o destro di **`p`** e aggiorna il rispettivo puntatore di **`p`** per farlo puntare a **`c`**.
3. **Aggiornamento del figlio:** Infine, se il figlio **`c`** esiste (cioè non è **`NIL`**), il suo puntatore al genitore (**`c.parent`**) viene aggiornato per farlo puntare al suo nuovo padre **`p`**.

![image.png](Alberi%20Binari/image%208.png)