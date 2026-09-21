[[UNIBO_ricky/primo_anno/Algoritmi/Appunti/Algoritmi e strutture dati|← Algoritmi e strutture dati]]

**Obiettivo**: mantenere bilanciato un BST, anche a seguito di inserimenti e rimozioni di nodi in modo da avere **costo** $\textbf{O(log n)}$. Le operazioni sono **auto-bilancianti**.

> [!TIP]
> Per un'implementazione interattiva e visuale di albero AVL con rotazioni (in Python / Cytoscape), vedi il file di codice sorgente: [[UNIBO_ricky/primo_anno/Algoritmi/avl.py|avl.py]].

<aside>
💡

Il **fattore di bilanciamento** $\beta(v)$ di un nodo $v$ è dato dalla differenza tra l’altezza del sottoalbero sinistro e destro di $v$:

$$
\beta(v)=\text{altezza}(v.left)-\text{altezza}(v.right)
$$

</aside>

<aside>
💡

Un albero si dice **bilanciato in altezza** se per ogni nodo $v$ le altezze dei suoi sottoalberi sinistro ($v$v.left) e destro ($v$.right) differiscono al più di uno: 

$$
|\beta(v)|\leq1
$$

</aside>

Un **albero AVL** è un **albero binario di ricerca bilanciato in altezza**. 

![image.png](Alberi%20AVL/image.png)

# Albero di Fibonacci

Sia $n_h$ il numero di nodi di un albero di Fibonacci di altezza $h$, per costruzione abbiamo che: 

$$
n_h=n_{h-1}+n_{h-2}+1
$$

$$
n_h = F_{h+3}-1
$$

$$
h = \Theta(log \space n)
$$

# Rotazioni

Nella rotazione SX, il ramo SX del nodo DX del perno diventa il ramo DX del nodo perno, simmetrico per la rotazione DX.

![image.png](Alberi%20AVL/image%201.png)

## Sbilanciamento SS $\to$ rotazione DX

![image.png](Alberi%20AVL/image%202.png)

## Sbilanciamento SD $\to$ rotazione SXDX

![image.png](Alberi%20AVL/image%203.png)

## Riassunto

- Sbilanciamento SS: $β(u)$ = 2 e $β$($u$.left) $≥$ 0
    - Rotazione DX su $u$
- Sbilanciamento DD: $β(u)$ = −2 e $β$($u$.right) $≤$ 0
    - Rotazione SX su $u$
- Sbilanciamento SD: $β$(u) = 2 e $β$($u$.left) = −1
    - Rotazione SX su $u$.left
    - Rotazione DX su $u$
- Sbilanciamento DS: $β(u)$ = −2 e $β$($u$.right) = 1
    - Rotazione DX su $u$.right
    - Rotazione SX su $u$

# Operazioni

## Insert $\Theta(log n)$

**Un inserimento causa sbilanciamento al peggio in un solo nodo.**

- Si inserisce il nuovo nodo;
- si riaggiornano le altezze dei sotto-alberi, eventualmente cambiate;
    - nel caso peggiore, tale aggiornamento dovrà essere effettuato per tutti i nodi nel cammino del nodo inserito fino alla radice $\Theta(log \space n)$.
- Se un nodo presenta fattore di bilanciamento $\pm2$ occorre ribilanciare l’albero con la procedura di ribilanciamento, dopo un ribilanciamento non continuiamo ad aggiornare le altezze.

## Delete $\Theta(log n)$

Quando si invoca la procedura di rimozione su un AVL, l'algoritmo gestisce **3 casi distinti**:

### **Caso 1**

**Il nodo da rimuovere è una foglia.** In questo caso il nodo viene semplicemente eliminato e staccato dal padre.

### **Caso 2**

**Il nodo ha un solo figlio, destro o sinistro.** In questo caso, il nodo da eliminare viene semplicemente "scavalcato". Il suo unico figlio prende il suo posto, venendo agganciato direttamente al genitore del nodo rimosso.

### **Caso 3**

**Il nodo ha due figli.** Se il nodo da eliminare ha due figli, la procedura è la seguente:

1. Si cerca il **predecessore** del nodo da eliminare. Il predecessore è il nodo con la chiave massima presente nel suo sottoalbero sinistro (puoi pensarlo come il numero immediatamente più piccolo di quello che stai eliminando). In alternativa, si può usare il successore.
2. Si **copia la chiave (e i dati)** del predecessore all'interno del nodo che volevi inizialmente eliminare.
3. A questo punto, il problema si sposta: devi rimuovere il nodo predecessore originale. Ma c'è un vantaggio matematico: per definizione, il predecessore non può avere un figlio destro (altrimenti non sarebbe il massimo del sottoalbero). Quindi, il predecessore originario rientrerà per forza nel **Caso 1 (è una foglia)** o nel **Caso 2 (ha solo il figlio sinistro)**. Il nodo viene quindi rimosso facilmente.

Dopo l'eliminazione fisica di un nodo (o del suo predecessore, nel caso avesse due figli), **gli unici nodi che possono subire una variazione di altezza nei loro sottoalberi sono esclusivamente i suoi antenati**, ovvero i nodi che si trovano sul percorso diretto che va dal nodo fisicamente rimosso fino alla radice dell'albero, quindi questi ultimi andranno eventualmente ri-bilanciati.

![image.png](Alberi%20AVL/image%204.png)