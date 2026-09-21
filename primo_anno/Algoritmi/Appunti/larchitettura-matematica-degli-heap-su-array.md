[[UNIBO_ricky/primo_anno/Algoritmi/Appunti/Algoritmi e strutture dati|← Algoritmi e strutture dati]]

# L’Architettura Matematica degli Heap su Array

La memorizzazione e la gestione delle relazioni di parentela in un d-heap (o in un binary heap) tramite un semplice array sono garantite dalle proprietà strutturali degli heap.

Il segreto sta tutto nella definizione strutturale degli heap e nel modo in cui vengono “schiacciati” dentro un array. Ecco perché non c’è bisogno di cercare manualmente il padre e non c’è alcun rischio di finire nella cella sbagliata:

**1. L’assenza di “buchi” (L’albero quasi perfetto)**
Per definizione, un d-heap (così come il binary heap) è un albero “quasi perfetto”: tutti i suoi livelli devono essere completamente pieni, e le foglie dell’ultimo livello devono essere accatastate tutte a sinistra senza lasciare spazi vuoti.
Quando traduci questo albero in un array, lo fai **leggendolo livello per livello, da sinistra a destra**. La radice va in posizione 1; i suoi $d$ figli occupano le posizioni da 2 a $d+1$; i nipoti continuano subito dopo, e così via.
Questo significa che i nodi dell’albero riempiono l’array in modo **totalmente contiguo**. Se l’heap ha $n$ elementi, occuperà esattamente le prime $n$ celle dell’array, senza saltarne nemmeno una.

**2. La “prima cella vuota” è matematicamente l’unico posto giusto**
Proprio perché l’array è contiguo e segue la lettura da sinistra a destra, l’indice $n+1$ (la prima cella vuota) corrisponde **fisicamente ed esattamente** all’unico posto valido in cui puoi appendere un nuovo nodo nell’albero per mantenerlo “compattato a sinistra”. Inserendolo lì, non rischi di sovrascrivere nessun figlio o padre di qualcun altro, perché stai letteralmente espandendo la frontiera dell’albero di un passo.

**3. Le formule matematiche sostituiscono i puntatori**
In un albero normale (basato su nodi e puntatori) saresti costretto a fare esattamente quello che dicevi tu: scendere nell’albero, cercare un nodo genitore con un “posto libero” tra i figli, e collegare il nuovo nodo.
Negli heap basati su array, invece, **i puntatori non esistono**. Le relazioni parentali non sono “frecce” disegnate in memoria, ma sono **proprietà intrinseche degli indici**, garantite dalla struttura senza buchi di cui parlavamo al punto 1.

La formula **$\lfloor(i-1)/d\rfloor$** (oppure $\lfloor i/2 \rfloor$ nei binary heap) non è un’istruzione per “creare” un legame, ma è una bussola matematica :
* Ti sta dicendo: *“Ehi, se hai messo il nuovo nodo nell’indice $i$, la matematica garantisce al 100% che il suo genitore logico si trova all’indice calcolato da questa formula”*.

**In sintesi: come avviene l’Insert?**
Quando fai un’operazione di `insert`:
1. Aggiungi il nuovo nodo nell’indice $i$ (che è l’ultimo posto vuoto, es. $n+1$).
2. A questo punto la relazione è già stabilita implicitamente dall’indice stesso. Non devi collegare nulla.
3. Chiami la procedura `muoviAlto` (`moveUp`) passandole l’indice $i$.
4. La procedura calcola matematicamente l’indice del padre facendo $\lfloor(i-1)/d\rfloor$ e va a guardare direttamente in quella cella dell’array.
5. Se il nuovo arrivato ha una priorità maggiore del padre, scambia semplicemente i valori tra le due celle dell’array e ripete il controllo salendo verso l’alto.

Questo stratagemma matematico è ciò che rende gli heap su array incredibilmente compatti nella memoria ed efficienti!