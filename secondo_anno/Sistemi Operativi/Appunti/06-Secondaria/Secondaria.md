# Dispositivi a blocchi e a caratteri
## Interfaccia di comunicazione a blocchi
- Lettura e scrittura di dati a blocchi, tipicamente tra 512 e 1024 byte.
- Raw I/O: operazioni di read, write e seek direttamente sui blocchi.
- Accesso tramite file system: operazioni di read, write e seek su file, gestite da uno strato software superiore.
- Accesso tramite memory-mapped I/O: il file viene mappato nello spazio di memoria virtuale del processo e manipolato tramite istruzioni di load e store della CPU.
## Interfaccia di comunicazione a caratteri
- Lettura e scrittura di dati un singolo carattere alla volta.
- Raw I/O: operazioni di get e put di un singolo carattere.
- Bufferizzazione: gestione e trasferimento a livello di riga.
# Tecniche di gestione dei dispositivi I/O
## Buffering
- Gestisce la differenza di velocità operativa tra produttore e consumatore.
- Implementa la semantica di copia per le operazioni di I/O.
## Caching
- Mantiene una copia accessibile di dati già esistenti altrove, a differenza del buffer che ospita l'unica istanza temporanea del dato durante il trasferimento.
## Spool
- Buffer dedicato alla raccolta di dati di output per dispositivi non condivisibili o incapaci di gestire flussi paralleli concorrenti, come le stampanti.
# Scheduling del disco
## FIFO
- Politica equa (*fair*).
- Non minimizza il numero di seek.
- Esente da starvation.
![[Pasted image 20261120154851.png|517]]
## SSTF: shortest seek time first
- Seleziona la richiesta con la distanza minore dalla posizione corrente della testina.
- In caso di parità di distanza, la direzione viene scelta casualmente.
- Può provocare starvation per le tracce lontane dalla testina.
![[Pasted image 20261120154924.png|562]]
## LOOK
- La testina si muove lungo una direzione prestabilita, servendo le richieste incontrate sul percorso.
- Quando raggiunge l'ultima richiesta nella direzione corrente, inverte il verso di marcia e serve le richieste opposte.
- Non arriva fino al bordo fisico del disco se non vi sono richieste oltre l'ultima servita.
- Efficiente, ma il tempo medio di accesso non è omogeneo: le tracce centrali risultano statisticamente privilegiate.
- Riduce il rischio di starvation rispetto a SSTF, pur non eliminandolo del tutto.
![[Pasted image 20261120154941.png|635]]
## C-LOOK
- Funziona come LOOK, ma la scansione utile avviene in una sola direzione prefissata.
- Raggiunta l'ultima richiesta nella direzione di marcia, la testina salta direttamente alla richiesta con indirizzo più basso senza servire richieste intermedie durante il tragitto di ritorno.
- Garantisce un tempo di attesa più uniforme rispetto a LOOK.
![[Pasted image 20261120144446.png|627]]
## Starvation negli algoritmi di posizionamento

> [!NOTE] Starvation != deadlock
> - **Starvation**: è l'attesa per un **tempo indefinito** di un processo pronto all'esecuzione, causata da una politica di gestione che continua a privilegiare altri processi. Non si tratta di un blocco logico insuperabile: adottando un'opportuna politica di assegnamento delle risorse il processo può riprendere l'esecuzione.
> - **Deadlock**: è un blocco **definitivo e permanente** dovuto a una dipendenza circolare sulle risorse, che rende impossibile per i processi coinvolti proseguire l'esecuzione.

La testina può rimanere bloccata sullo stesso cilindro per un tempo indefinito se arrivano continue richieste per quel cilindro. Questo fenomeno si verifica per tre motivi:
1. **Assenza di seek per lo stesso cilindro**: il seek meccanico del braccio costituisce la fase più lenta dell'accesso; se la testina è già posizionata sul cilindro corretto, serve solo la latenza di rotazione.
2. **Servizio immediato dei nuovi arrivi**: gli scheduler che ottimizzano il percorso tendono a servire subito i blocchi adiacenti o coincidenti con la posizione corrente.
3. **Starvation degli altri cilindri**: un flusso continuo di richieste sullo stesso cilindro monopolizza il disco, bloccando l'avanzamento del braccio verso cilindri differenti.
Questo comportamento non riguarda solo LOOK e C-LOOK, ma si presenta in tutti gli algoritmi di scheduling che privilegiano la vicinanza della testina, inclusi SSTF, SCAN e C-SCAN.
## Risoluzione della starvation: tecnica a doppia coda
- La coda delle richieste viene separata in due sotto-code distinte.
- Mentre lo scheduler elabora e soddisfa le richieste della prima coda, tutti i nuovi arrivi vengono inseriti nella seconda coda.
- Al completamento delle richieste della prima coda, i ruoli delle due code vengono invertiti.
# RAID
L'obiettivo dell'architettura RAID (Redundant Array of Independent Disks) è incrementare le prestazioni di I/O parallelizzando le operazioni su più dischi indipendenti e offrire tolleranza ai guasti tramite ridondanza e codici di parità.
## RAID 0: striping
- Nessuna ridondanza o tolleranza ai guasti.
- I dati sono suddivisi in segmenti detti *strip* (blocchi o settori) distribuiti consecutivamente e ciclicamente tra i dischi dell'array.
- Consente accessi paralleli aumentando la banda di lettura e scrittura sia su singoli trasferimenti di grandi dimensioni, sia su carichi con molteplici richieste indipendenti concorrenti.
![[Pasted image 20261120145405.png|422]]
## RAID 1: mirroring
- Ridondanza completa: i dati sono duplicati integralmente su due insiemi separati di dischi.
- Si basa sullo striping con replica dei singoli blocchi su un disco gemello, raddoppiando il costo per unità di memorizzazione.
- In lettura, la richiesta può essere instradata verso il disco con tempo di seek minore.
- In scrittura, il dato deve essere scritto su entrambi i dischi: la velocità è limitata dal disco con tempo di completamento maggiore.
![[Pasted image 20261120145437.png|420]]
## RAID 4
- Utilizza data striping a blocchi di dimensione rilevante insieme a un disco dedicato per la parità.
- Viene calcolato uno strip di parità bit a bit tramite operazione XOR su tutti gli strip dati omologhi:
$$S_{\text{parità}} = S_0 \oplus S_1 \oplus \dots \oplus S_{n-1}$$
- In caso di guasto a un disco dati, il blocco perso viene ricostruito leggendo tutti i blocchi superstiti e il blocco di parità.
![[Pasted image 20261120145800.png]]
### Aggiornamento di un blocco e calcolo algebrico dello XOR
Per modificare un singolo blocco dati $S_1$ con il nuovo valore $S'_1$ senza dover rileggere tutti gli altri dischi dell'array ($S_0, S_2, S_3$), si sfrutta la proprietà involutoria dello XOR per cui $X \oplus X = 0$:
1. Definizione della parità iniziale con dischi da $S_0$ a $S_3$:
$$S_4 = S_0 \oplus S_1 \oplus S_2 \oplus S_3$$
2. Nuova parità teorica con $S'_1$:
$$S'_4 = S_0 \oplus S'_1 \oplus S_2 \oplus S_3$$
3. Inserimento dell'elemento nullo $S_1 \oplus S_1 = 0$:
$$S'_4 = S_0 \oplus S_1 \oplus S_2 \oplus S_3 \oplus S_1 \oplus S'_1$$
4. Sostituzione della vecchia parità $S_4$:
$$S'_4 = S_4 \oplus S_1 \oplus S'_1$$
L'aggiornamento richiede quindi solo quattro operazioni di I/O indipendentemente dal numero di dischi dell'array:
- Lettura del vecchio blocco dati $S_1$.
- Lettura della vecchia parità $S_4$.
- Scrittura del nuovo blocco dati $S'_1$.
- Scrittura della nuova parità $S'_4$.
## RAID 5
- Funziona con il medesimo principio algebrico di RAID 4, ma i blocchi di parità sono distribuiti uniformemente su tutti i dischi invece di risiedere su un'unità dedicata, eliminando il collo di bottiglia del disco di parità singolo.
- Penalizzazione in scrittura: la modifica di un singolo blocco dati richiede comunque 4 operazioni di I/O (lettura vecchio dato, lettura vecchia parità, scrittura nuovo dato, scrittura nuova parità).
- Capacità utile: la capienza complessiva si riduce dello spazio equivalente a un disco ($N - 1$).
- Impatto sui guasti: in caso di guasto a un disco, la ricostruzione richiede la lettura di tutti gli altri dischi attivi, determinando degrado prestazionale e vulnerabilità a un secondo guasto contemporaneo.
![[Pasted image 20261120150216.png]]
## RAID 6
- Estensione di RAID 5 con due strip di parità indipendenti distribuiti tra i dischi per ciascun livello di striping.
- Tolleranza ai guasti: resiste alla perdita contemporanea di due dischi; sono necessari tre guasti simultanei per perdere dati.
- Capacità utile: la capienza utile cala dell'equivalente di due dischi ($N - 2$).
- Scrittura: calcolo e aggiornamento di due blocchi di parità per ogni scrittura, con ulteriore carico sul controller e overhead di I/O rispetto a RAID 5.