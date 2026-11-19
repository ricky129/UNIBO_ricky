**Contigua**: tutto lo spazio assegnato da un processo è allocato contiguamente.
**statica**: un processo deve mantenere la propria aerea di memoria dal caricamento alla terminazione, non è possibile rilocarlo.
# Allocazione a partizioni fisse
La memoria disponibile viene suddivisa in partizioni. **Statica e contigua, molto semplice ma spreco di memoria.**
Se un processo occupa una dimensione inferiore a quella della partizione che lo contiene, lo spazio non utilizzato è sprecato e causa **frammentazione interna**. il fenomeno della frammentazione interna non è limitata all'allocazione a partizioni fisse, ma è generale a tutti gli approcci in cui è possibile allocare più memoria di quanto richiesto (per motivi di organizzazione).
# Allocazione a partizioni dinamiche
Statica e contigua. La **memoria viene assegnata ai processi nella quantità richiesta**, possono esserci diverse **zone inutilizzate** per effetto della terminazione dei processi oppure per non completo utilizzo dell'area disponibile da parte dei processi attivi: **frammentazione esterna**. I processi possono essere **compattati**, ma è un'operazione molto onerosa e non può essere fatta in sistemi interattivi.
![[Pasted image 20261119110757.png]]
## Strutture dati
Abbiamo bisogno di una struttura dati per mantenere informazioni sulle zone libere e sulle zone occupate.
### **Mappa di bit**
Ad ogni unità di allocazione corrisponde un bit in una bitmap, se libera `0` sennò `1`.
![[Pasted image 20261119111401.png]]
Trade-off fra dimensione della bitmap è frammentazione interna.
**Vantaggi**: la struttura dati ha dimensione fissa e calcolabile a priori.
**Svantaggi**: per individuare uno spazio di memoria di dimensione $k$ unita, è necessario cercare una sequenza di $k$ bit 0 consecutivi in generale, tale operazione è $O(m)$, dove $m$ rappresenta il numero di unita di allocazione.
### **Lista con puntatori**
Si mantiene una lista dei blocchi allocati e liberi di memoria, ogni elemento della lista specifica se si tratta di un processo $P$ o di un blocco libero $H$ e la dimensione del segmento.
![[Pasted image 20261119111753.png]]
- **Allocazione di memoria**: un blocco viene selezionato e suddiviso in due parti:
	- un blocco processo della dimensione desiderata;
	- un blocco libero con quanto rimane del blocco iniziale.
	Se la dimensione del processo è uguale a quella del blocco scelto, si crea solo un nuovo blocco processo.
	![[Pasted image 20261119112608.png]]
- **Deallocazione memoria**: a seconda dei blocchi vicini, lo spazio liberato può creare un nuovo blocco libero, oppure essere accorpato ai blocchi vicini. L'operazione può essere fatta in tempo $O(1)$.
	![[Pasted image 20261119112716.png]]
	**Selezione blocco libero**:
	- **First fit**: score la lista dei blocchi liberi fino a quando non trova il primo segmento
vuoto grande abbastanza da contenere il processo
Next Fit
+ come First Fit, ma invece di ripartire sempre dallinizio, parte dal punto dove
si era fermato all'ultima allocazione
	Next Fit & stato progettato per evitare di frammentare continuamente linizio
della memoria ma sorprendentemente, ha performance peggiori di First Fit.
Best Fit
+ seleziona il pid piccolo fra i blocchi liberi presenti in memoria
	pid lento di First Fit, in quanto richiede di esaminare tutti i blocchi liberi
presenti in memoria
	genera pill frammentazione di First Fit, in quanto tende a riempire la
memoria di blocchi liberi troppo piccoli
Worst fit
+ seleziona il piu grande fra i blocchi liberi presenti in memoria
	proposto per evitare i problemi di frammentazione di First/Best Fit
	rende difficile 'allocazione di processi di grosse dimensioni.
# Paginazione
Per **risolvere i problemi di frammentazione**, oggi si usa la paginazione. Necessita di hardware adeguato.
Lo spazio di indirizzamento logico di un processo
+ viene suddiviso in un insieme di blocchi di dimensione fissa
chiamati pagine
La memoria fisica
+ viene suddivisa in un insieme di blocchi della stessa dimensione
delle pagine, chiamati frame
Quando un processo viene allocato in memoria:
+ vengono reperiti ovunque in memoria un numero sufficiente di
frame per contenere le pagine del processo
![[Pasted image 20261119113521.png]]![[Pasted image 20261119113529.png]]
# Segmentazione
Uno spazio di indirizzamento logico è dato da un insieme di segmenti. un segmento & un'area di memoria (logicamente continua)
contenente elementi tra loro affini

ogni segmento & caratterizzato da un nome (normalmente un
indice) e da una lunghezza

ogni riferimento di memoria & dato da una coppia

<nome segmento, offset>
![[Pasted image 20261119114357.png]]
