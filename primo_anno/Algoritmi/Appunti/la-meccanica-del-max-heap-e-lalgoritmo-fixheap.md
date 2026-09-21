[[UNIBO_ricky/primo_anno/Algoritmi/Appunti/Algoritmi e strutture dati|← Algoritmi e strutture dati]]

# La Meccanica del Max-Heap e l’Algoritmo fixHeap

Nell’operazione di rimozione del massimo (`deleteMax`) in un max-heap, l’inserimento diretto del secondo valore più grande nella radice violerebbe i requisiti strutturali della rappresentazione ad array. La rimozione del valore massimo sposta l’ultimo elemento dell’array (una foglia dell’albero) nella posizione della radice, ristabilendo l’ordinamento tramite la procedura `fixHeap`.

I motivi principali di questa scelta sono:

### 1. Mantenere la forma ad “albero quasi perfetto” (Contiguità dell’Array)

Un heap deve rispettare il vincolo strutturale di essere un albero binario quasi perfetto: tutti i livelli devono essere completi, ad eccezione dell’ultimo le cui foglie devono essere compattate a sinistra. Grazie a questa proprietà, l’heap può essere implementato in un array senza l’uso di puntatori, dove la radice si trova in `A[1]` e l’ultimo nodo in `A[heapsize]`.

Quando si elimina la radice, l’altezza complessiva dell’heap diminuisce. Per garantire che l’array rimanga compatto senza introdurre posizioni vuote intermedie, l’unico nodo eliminabile fisicamente dalla memoria è l’ultimo dell’array.

Promuovere direttamente il secondo valore più grande lascerebbe una posizione vuota (un “buco”) che dovrebbe essere colmata ricorsivamente dai figli, rischiando di creare una cella vuota che non coincide con l’ultima posizione dell’array, violando così il requisito di contiguità.

### 2. Ripristino dell’ordinamento tramite `fixHeap`

Lo spostamento dell’ultimo elemento alla radice preserva la struttura compatta dell’array in tempo $O(1)$, ma viola la proprietà del max-heap (la nuova radice ha solitamente un valore piccolo). Per correggere l’anomalia, viene chiamata la procedura `fixHeap`.

Al primo passo, `fixHeap` confronta la radice temporanea con i suoi due figli e la scambia con il figlio di valore maggiore (che corrisponde al secondo valore più grande dell’intero heap). In questo modo, il secondo valore più grande sale automaticamente alla radice fin dal primo scambio, mentre l’elemento temporaneo scende fino a ristabilire le corrette relazioni di ordinamento con un costo computazionale di $\Theta(\log n)$.