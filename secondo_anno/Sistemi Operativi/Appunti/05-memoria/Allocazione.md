# Modelli di allocazione della memoria
- **Contigua**: tutto lo spazio assegnato a un processo è allocato contiguamente.
- **Statica**: un processo mantiene la propria area di memoria dal caricamento alla terminazione, senza possibilità di rilocazione.

## Allocazione a partizioni fisse
La memoria disponibile viene suddivisa in partizioni prefissate. È un modello statico e contiguo, semplice da implementare ma causa di spreco di memoria.
Se un processo occupa una dimensione inferiore a quella della partizione che lo ospita, lo spazio residuo non utilizzato genera **frammentazione interna**. La frammentazione interna si verifica in tutti gli approcci in cui, per ragioni organizzative, la memoria assegnata è maggiore di quella effettivamente richiesta.

## Allocazione a partizioni dinamiche
Modello statico e contiguo. La memoria viene assegnata ai processi nella quantità esatta richiesta al caricamento. Durante l'esecuzione possono formarsi zone libere non contigue a causa della terminazione dei processi o dell'alternanza delle allocazioni, fenomeno noto come **frammentazione esterna**.
I processi possono essere ricompattati spostando le aree occupate per unire i blocchi liberi, ma l'operazione è molto onerosa e impraticabile nei sistemi interattivi.

![[Pasted image 20261119110757.png]]

### Strutture dati per la gestione dei blocchi
Il sistema operativo mantiene traccia delle zone libere e occupate mediante strutture dedicate.

#### Mappa di bit
A ogni unità di allocazione corrisponde un bit in una bitmap: valore `0` se l'unità è libera, `1` se occupata.

![[Pasted image 20261119111401.png]]

Esiste un compromesso tra dimensione della bitmap e frammentazione interna: unità di allocazione più piccole riducono lo spreco per processo ma ingrandiscono la mappa di bit.
- **Vantaggi**: dimensione della struttura fissa e calcolabile a priori.
- **Svantaggi**: per allocare uno spazio di dimensione $k$ unità occorre cercare una sequenza di $k$ bit a zero consecutivi. L'operazione ha costo $O(m)$, dove $m$ indica il numero totale di unità di allocazione.

#### Lista collegata
Si mantiene una lista concatenata dei blocchi allocati e liberi. Ogni nodo specifica se il segmento corrisponde a un processo ($P$) o a un blocco libero ($H$, *hole*), oltre alla dimensione del segmento stesso.

![[Pasted image 20261119111753.png]]

- **Allocazione**: un blocco libero sufficientemente capiente viene diviso in due parti:
  - un blocco processo della dimensione richiesta;
  - un blocco libero residuo con la memoria rimanente.
  Se la dimensione richiesta coincide con quella del blocco, il blocco libero viene interamente convertito in blocco processo.
  ![[Pasted image 20261119112608.png]]
- **Deallocazione**: al rilascio della memoria, il blocco occupato torna libero e viene fuso con eventuali blocchi liberi adiacenti, a sinistra o a destra, per evitare frammentazione inutile. In una lista doppiamente concatenata l'operazione richiede tempo $O(1)$.
  ![[Pasted image 20261119112716.png]]

#### Politiche di selezione del blocco libero
- **First fit**: scorre la lista partendo dall'inizio e seleziona il primo blocco libero abbastanza grande da contenere il processo. È veloce e mediamente efficiente.
- **Next fit**: variante di first fit che riprende la scansione dal punto in cui si era interrotta l'ultima allocazione, anziché ripartire ogni volta dalla testa. È stata introdotta per non concentrare i blocchi liberi all'inizio della memoria, ma nella pratica offre prestazioni peggiori di first fit.
- **Best fit**: esamina tutti i blocchi liberi in memoria e seleziona il più piccolo tra quelli in grado di soddisfare la richiesta. È più lenta di first fit, dovendo scandire l'intera lista, e genera maggiore frammentazione lasciando piccoli frammenti residui difficilmente riutilizzabili.
- **Worst fit**: seleziona il blocco libero più grande disponibile per evitare la creazione di frammenti minuscoli, ma rende complessa l'allocazione successiva di processi di grandi dimensioni.

## Paginazione
La paginazione supera la necessità di allocazione contigua ed elimina la frammentazione esterna. Richiede supporto hardware dedicato, in particolare la MMU (Memory Management Unit).
- **Spazio logico**: l'indirizzamento virtuale del processo è suddiviso in blocchi di dimensione fissa denominati **pagine**.
- **Memoria fisica**: la RAM è suddivisa in blocchi della stessa dimensione delle pagine, denominati **frame** (o telai).
- **Allocazione**: per allocare un processo è sufficiente individuare un numero di frame liberi pari al numero di pagine richieste, indipendentemente dalla loro contiguità fisica.

![[Pasted image 20261119113521.png]] ![[Pasted image 20261119113529.png]]

## Segmentazione
La segmentazione supporta la visione logica della memoria da parte del programmatore. Lo spazio di indirizzamento logico è costituito da un insieme di **segmenti**, ciascuno corrispondente a un'area logicamente contigua di elementi omogenei, ad esempio codice, dati globali, heap o stack.
- Ogni segmento è individuato da un nome o indice logico e da una lunghezza (limite).
- Ogni indirizzo logico è formato da una coppia:

$$\langle \text{segmento}, \text{offset} \rangle$$

![[Pasted image 20261119114357.png]]

> [!example]- Caso d'esame: frammentazione interna con paginazione e segmentazione — Appello 2017-07-17 (g.2b)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2017-07-17-testo.pdf|scritto-2017-07-17 (g.2b)]]
>
> **Testo:**
> Applicando la paginazione con la segmentazione aumenta la frammentazione interna (rispetto alla paginazione senza segmentazione). Questa affermazione è vera o falsa, perché?
>
> **Soluzione:**
> **Vera.** Con la **sola paginazione** lo spazio logico di indirizzamento di un processo è gestito come un blocco unico: la frammentazione interna si presenta al più nell'**ultima pagina** del processo (in media mezza pagina). Applicando invece la **paginazione alla segmentazione**, ogni segmento logico (codice, dati, stack, heap, ecc.) ha una propria tabella delle pagine indipendente e viene allineato a pagine intere separatamente: quindi si può verificare frammentazione interna sull'ultima pagina di **ciascun segmento**, aumentando in media lo spreco di memoria proporzionalmente al numero di segmenti.