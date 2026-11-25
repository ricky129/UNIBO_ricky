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
## Bufferizzazione, partizionamento e gestione raw
- I dischi fisici sono suddivisi in **partizioni** logiche indipendenti per separare sistemi operativi, file system e aree dedicate.

> [!example]- Caso d'esame: partizionamento del disco e partizioni senza file system — Appelli 2018-01-22 (g.2a), 2019-05-18 (g.2b)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2018-01-22-testo.pdf|scritto-2018-01-22 (g.2a)]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2019-05-18-testo.pdf|scritto-2019-05-18 (g.2b)]]
>
> **Testo:**
> - *2018-01-22 (g.2a)*: A cosa serve partizionare un disco? Fornire esempi pratici di uso di dischi partizionati.
> - *2019-05-18 (g.2b)*: Esistono partizioni del disco che vengono usate senza creare su di esse strutture di file system? Perché?
>
> **Soluzione:**
> - **Scopo ed esempi pratici (`2018-01-22`)**: partizionare un disco consente di suddividere logicamente un'unica unità fisica in volumi indipendenti per: ospitare più sistemi operativi o file system diversi (*multi-boot*, es. partizione EFI FAT32 + Windows NTFS + Linux ext4), isolare aree del sistema (`/boot`, `/home`, `/var`) così che il riempimento dei dati utente o dei log non blocchi la root `/`, applicare opzioni di mount o criteri di backup differenziati, e allocare una partizione dedicata allo swap.
> - **Partizioni usate senza file system (`2019-05-18`)**: **sì**. Gli esempi principali sono:
>   - le **partizioni di swap**, gestite direttamente dal paginatore della memoria virtuale a blocchi/pagine senza l'overhead di directory e inode;
>   - le **raw partition per DBMS** ad alte prestazioni, in cui il database gestisce direttamente B-tree, caching e journaling sul dispositivo a blocchi evitando il doppio buffering e le semantiche del file system;
>   - i volumi membri di **RAID software / LVM**, contenitori cifrati o partizioni di **bootloader/BIOS boot**.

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

> [!example]- Caso d'esame: scopo del RAID, backup e programmi errati — Appelli 2018-07-17 (g.2c), 2019-02-14 (g.2b)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2018-07-17-testo.pdf|scritto-2018-07-17 (g.2c)]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2019-02-14-testo.pdf|scritto-2019-02-14 (g.2b)]]
>
> **Testo:**
> - *2018-07-17 (g.2c)*: A cosa serve gestire batterie di dischi con metodologia RAID? È necessario fare backup dei dati memorizzati in RAID?
> - *2019-02-14 (g.2b)*: La metodologia RAID protegge dall'esecuzione di programmi errati che rovinano i dati? Perché?
>
> **Soluzione:**
> RAID serve ad aumentare le prestazioni di I/O (mediante striping parallelo) e/o la tolleranza ai **guasti fisici** dei dischi garantendo continuità di servizio alla rottura di un'unità.
> Tuttavia **non sostituisce il backup e non protegge da bug software, cancellazioni accidentali (`rm -rf`), malware/ransomware o errori del file system**: qualsiasi scrittura errata o distruzione logica comandata da un programma viene immediatamente replicata su tutti i dischi speculari (RAID 1) o incorporata nel ricalcolo della parità (RAID 5), rovinando nello stesso istante anche le copie ridondanti.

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

> [!example]- Caso d'esame: prestazioni RAID 0 vs RAID 5 su $N$ dischi — Appello 2017-02-09 (g.2d)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2017-02-09-testo-generale.pdf|scritto-2017-02-09 (g.2d)]]
>
> **Testo:**
> Dati $N$ dischi aventi le stesse caratteristiche, il tempo medio di accesso è minore se creiamo con essi un cluster RAID0 o uno RAID5? Stimare la perdita di prestazione del più lento rispetto al più veloce.
>
> **Soluzione:**
> Il tempo medio di accesso è minore (quindi è più veloce) con **RAID 0**:
> - **In scrittura casuale di singoli blocchi** (*small write penalty*): RAID 0 effettua **1 sola operazione** sul disco di destinazione; RAID 5, dovendo aggiornare anche la parità ($P' = P \oplus D_{\text{old}} \oplus D_{\text{new}}$), richiede **4 operazioni di I/O** (2 letture per vecchio dato e vecchia parità + 2 scritture per nuovo dato e nuova parità). RAID 5 subisce quindi un rallentamento fino a un fattore **$4\times$** (perdita di circa il **75%** rispetto a RAID 0, o $2\times$ assumendo letture/scritture rispettivamente parallelizzate su due dischi diversi in un singolo ciclo di rotazione/seek).
> - **In lettura / scritture sequenziali di intere stripe**: in lettura entrambi distribuiscono i dati su tutti gli $N$ dischi (con piccola differenza solo per il recupero della quota parità); in scrittura sequenziale a stripe intere la parità si calcola al volo sui nuovi dati senza riletture, quindi RAID 5 scrive $N-1$ blocchi utili su $N$ dischi perdendo una frazione **$1/N$** di banda rispetto a RAID 0.

> [!example]- Caso d'esame: confronto tra RAID 1 e RAID 5 — Appelli 2018-02-12 (g.2c), 2019-09-13 (g.2b), 2020-01-15 (g.2c), 2020-02-20 (g.2c), 2021-05-26 (g.2d)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2018-02-12-testo.pdf|scritto-2018-02-12 (g.2c)]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2019-09-13-testo.pdf|scritto-2019-09-13 (g.2b)]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2020-01-15-testo.pdf|scritto-2020-01-15 (g.2c)]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2020-02-20-testo.pdf|scritto-2020-02-20 (g.2c)]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2021-05-26-testo.pdf|scritto-2021-05-26 (g.2d)]]
>
> **Testo:**
> - *2018-02-12 (g.2c) / 2020-01-15 (g.2c) / 2020-02-20 (g.2c)*: Con lo stesso numero di dischi, RAID1 o RAID5 consente di memorizzare più dati? Perché? Quale è più sicuro? Quando è indicato usare RAID 1 e quando RAID 5?
> - *2019-09-13 (g.2b) / 2021-05-26 (g.2d)*: Ha senso utilizzare RAID 5 con due dischi? Perché con due dischi si preferisce usare RAID 1 piuttosto che RAID 5?
>
> **Soluzione:**
> - **Capacità utile ($N \ge 3$)**: **RAID 5** memorizza più dati perché destina alla ridondanza l'equivalente di un solo disco di parità distribuita, offrendo capacità utile $(N-1)C$; il mirroring puro di **RAID 1** (o RAID 10 a coppie) usa invece almeno metà dei dischi per le copie esatte, offrendo capacità $C$ (o $(N/2)C$ in striping a coppie).
> - **Sicurezza e affidabilità**: **RAID 1 è più sicuro**. In caso di rottura di un disco, RAID 1 ricostruisce semplicemente copiando il singolo disco speculare (e in configurazioni a più coppie può tollerare anche più guasti se su coppie distinte). In RAID 5 la ricostruzione costringe a leggere intensivamente tutti gli $N-1$ dischi superstiti: se durante il *rebuild* si verifica un errore di lettura irrecuperabile o un secondo guasto su qualunque disco, l'intero array è perduto.
> - **Caso con 2 dischi (`2019-09-13`, `2021-05-26`)**: RAID 5 è definito per **$N \ge 3$ dischi**. Con $N=2$ dischi la parità XOR coincide con il blocco stesso ($P = D_1$), quindi si otterrebbe comunque la stessa capacità utile del 50% (1 disco su 2) pagando però l'overhead inutile della gestione/ricalcolo XOR e delle rotazioni di parità rispetto al mirroring diretto di RAID 1.
> - **Quando scegliere l'uno o l'altro**: usare **RAID 1** (o RAID 10) con 2 dischi oppure per carichi critici con molte scritture casuali piccole (es. database, log transazionali) dove serve massima sicurezza e zero penalità XOR; usare **RAID 5** con $N \ge 3$ dischi quando prevalgono letture/archiviazione e si vuole massimizzare lo spazio utile contenendo i costi.