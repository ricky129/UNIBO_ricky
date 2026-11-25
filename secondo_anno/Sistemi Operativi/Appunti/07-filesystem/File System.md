[[Indice|← Sistemi Operativi]]
# Struttura di un disco
Un disco è diviso in una o più **partizioni**, porzioni indipendenti del disco che possono ospitare file system distinti. Il primo settore dei dischi è il **Master Boot Record** o MBR:
- è utilizzato per fare il boot del sistema;
- contiene la **tabella delle partizioni**;
- contiene l'indicazione della partizione attiva.
Al boot, il MBR viene letto ed eseguito per caricare ed eseguire il **boot block**, ossia il primo settore di ogni partizione, che a sua volta carica ed esegue il sistema operativo. Il **superblock** contiene informazioni sul tipo di file system e sui parametri fondamentali della sua organizzazione.
![[Pasted image 20261123105625.png]]
![[Pasted image 20261123105825.png]]
# Metodi di allocazione
## Allocazione contigua
- I file occupano un insieme di blocchi fisici contigui su disco.
- **Vantaggi**: prestazioni eccezionali sia in accesso sequenziale sia in accesso diretto; tempo di seek della testina ridotto al minimo.
- **Svantaggi**: grave frammentazione esterna e difficoltà nell'estendere le dimensioni di un file in scrittura dinamica.
- **Casi d'uso ideali**: supporti a sola lettura, come CD-ROM, DVD o immagini ISO, oppure streaming continuo di file multimediali immutabili.

> [!example]- Caso d'esame: file system ad allocazione contigua — Appello 2018-01-22 (g.2c)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2018-01-22-testo.pdf|scritto-2018-01-22 (g.2c)]]
>
> **Testo:**
> Fornire esempi di file system con allocazione contigua, e spiegare perché sarebbe inefficiente usare altri metodi di allocazione nei casi d'uso tipici di questi file system.
>
> **Soluzione:**
> Un esempio classico di file system basato su allocazione contigua è **ISO 9660** (e in generale i formati per supporti ottici *read-only* come CD-ROM, DVD o immagini ISO).
> In questi casi d'uso i file sono scritti tutti insieme una volta sola in fase di creazione dell'immagine e **non crescono né vengono cancellati**: non sussiste quindi alcun problema di frammentazione esterna dinamica. Usare allocazione concatenata o indicizzata risulterebbe invece molto inefficiente perché:
> - i supporti ottici hanno tempi di *seek* meccanico molto lenti (oltre a cambio di velocità di rotazione CLV): leggere blocchi sparsi o dover prima accedere a blocchi indice/FAT degraderebbe fortemente la lettura sequenziale (es. streaming audio/video);
> - sprecherebbe prezioso spazio sul supporto per tabelle o blocchi di puntatori non necessari, mentre con l'allocazione contigua bastano l'indirizzo iniziale e la lunghezza per accedere direttamente a qualsiasi blocco $k$ con calcolo immediato ($\text{base} + k$).

## Allocazione concatenata e File Allocation Table
- Ciascun blocco di dati contiene un puntatore al blocco successivo della catena.
- **Problema originario**: l'accesso diretto richiede di scorrere tutti i blocchi su disco, causando molteplici seek lenti.
- **Soluzione FAT**:
  - i puntatori tra blocchi vengono estratti e centralizzati in una tabella detta **File Allocation Table**, o FAT, che può essere mantenuta in cache nella RAM;
  - la directory memorizza solo il numero del primo blocco del file;
  - per scorrere la sequenza dei blocchi di un file, il SO naviga la tabella FAT: ciascuna cella indica il blocco successivo fino a un terminatore speciale, come `0xFF` o `EOF`, mentre un valore dedicato come `0x00` indica un blocco libero.

> [!example]- Caso d'esame: analisi della tabella FAT — Appello 2024-05-29
> **Testo:**
> Data una tabella di allocazione FAT (in cui `FF` indica il terminatore di fine file `EOF`, `00` indica un blocco libero e le directory memorizzano il blocco iniziale dei file `A` e `C`): ricostruire la sequenza dei blocchi del `File A` (il cui primo blocco è `05`) e descrivere il procedimento per il `File C` (composto da 4 blocchi), individuando infine le principali inconsistenze strutturali possibili all'interno della tabella.
>
> **Soluzione:**
> - **Ricostruzione delle catene**:
>   - se il **File A** inizia nel blocco `05`: consultando la cella `05`, troviamo il valore `01`; andando alla cella `01`, troviamo `FF` come terminatore. Dunque il file A è composto dai blocchi `[05, 01]`.
>   - se il **File C** ha quattro blocchi prima del terminatore: si parte dal puntatore di directory e si segue la catena di indici saltando di cella in cella fino a incontrare `FF`.
> - **Inconsistenze e anomalie**:
>   - una cella con blocco marcato come occupato ma non raggiungibile da nessuna directory è un **blocco orfano** e causa perdita di spazio utilizzabile;
>   - un blocco che punta a sé stesso o una catena ciclica rappresenta un grave **errore strutturale** che provoca loop infiniti in lettura o scansione.

> [!example]- Caso d'esame: vantaggi, limiti di dimensione e utilizzo del file system FAT — Appelli 2017-06-19 (g.2d), 2018-06-21 (g.2b), 2018-07-17 (g.2b), 2019-07-15 (g.2c)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2017-06-19-testo.pdf|scritto-2017-06-19 (g.2d)]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2018-06-21-testo.pdf|scritto-2018-06-21 (g.2b)]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2018-07-17-testo.pdf|scritto-2018-07-17 (g.2b)]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2019-07-15-testo.pdf|scritto-2019-07-15 (g.2c)]]
>
> **Testo:**
> - *2017-06-19 (g.2d)*: Quali sono i vantaggi di usare una FAT rispetto ad una allocazione concatenata dove l'indirizzo del prossimo blocco dati viene memorizzato nel blocco dati stesso?
> - *2018-06-21 (g.2b)*: Come si calcola la lunghezza massima di un file che si può memorizzare su un file system di tipo FAT?
> - *2018-07-17 (g.2b)*: Perché il file system FAT viene ancora utilizzato?
> - *2019-07-15 (g.2c)*: Discutere la scelta di usare un file system FAT per una partizione contenente file soggetti a frequenti aggiornamenti e variazione di dimensione. È una scelta appropriata o no? Perché?
>
> **Soluzione:**
> - **Vantaggi rispetto alla lista nei blocchi dati (`2017-06-19 g.2d`)**:
>   1. **Accesso diretto rapido**: tutta la tabella FAT può essere tenuta in cache in RAM, consentendo di individuare l'$i$-esimo blocco senza eseguire $i$ lenti *seek* su disco;
>   2. **Dimensione utile dei blocchi potenza di 2**: l'intero blocco dati è disponibile per l'utente senza sottrarre 4 o 8 byte al puntatore, evitando copie disallineate.
> - **Lunghezza massima di un file (`2018-06-21 g.2b`)**:
>   - Dal punto di vista della struttura di indirizzamento della tabella, un file può concatenare al massimo tutti i cluster indirizzabili dal formato ($N_{\text{cluster}} \times \text{dim\_cluster}$, con $N_{\text{cluster}} \le 2^b - \text{valori riservati}$, ad es. $b = 12, 16, 28$ bit per FAT12/16/32).
>   - Nei formati reali FAT, inoltre, la voce di directory dedica **32 bit** senza segno al campo dimensione file: pertanto la lunghezza massima effettiva è $\min(\text{capacità dati partizione},\ 2^{32} - 1\text{ byte} \approx 4\text{ GiB} - 1\text{ B})$.
> - **Perché è ancora usato (`2018-07-17 g.2b`)**: semplicità estrema (implementabile con pochissima RAM/ROM da firmware UEFI — la partizione EFI usa FAT32 — e microcontrollori embedded) e compatibilità universale out-of-the-box tra tutti i sistemi operativi per supporti rimovibili (chiavette USB, schede SD).
> - **Scelta su file con frequenti aggiornamenti e cambi di dimensione (`2019-07-15 g.2c`)**: **no, è una scelta inappropriata**. FAT **non ha journaling** (un crash durante frequenti modifiche lascia facilmente catene troncate o cluster orfani), soffre di forte **frammentazione** dei file che crescono dinamicamente, concentra tutto l'aggiornamento su un'unica tabella centrale e manca di allocazione ad extent e permessi POSIX.

## Allocazione indicizzata e struttura di ext2
Nei sistemi UNIX e Linux, ad esempio `ext2`, `ext3` ed `ext4`, ogni file o directory è rappresentato da una struttura dati fissa su disco chiamata **inode**, ossia *index node*.
### Architettura dell'inode
L'inode contiene tutti i metadati del file. Il nome del file risiede invece nella directory genitrice.
La mappatura dei blocchi dati in un inode ext2 standard è strutturata a più livelli, in base alla dimensione del file:
1. **12 puntatori diretti**: puntano direttamente ai primi 12 blocchi dati del file, risultando ideali per file piccoli.
2. **1 puntatore indiretto singolo**: punta a un blocco su disco che contiene un array di puntatori a blocchi dati.
3. **1 puntatore indiretto doppio**: punta a un blocco di puntatori, ciascuno dei quali punta a un blocco di puntatori dati.
4. **1 puntatore indiretto triplo**: albero a 3 livelli per supportare file di grandi dimensioni.
### Struttura della directory: `ext2_dir_entry_2`
Una directory in ext2 è un file speciale contenente una lista di voci di tipo `ext2_dir_entry_2`:
- `inode`: numero dell'inode del file o sottodirectory;
- `rec_len`: lunghezza in byte della voce di directory, per consentire voci a lunghezza variabile;
- `name_len`: lunghezza in caratteri del nome del file;
- `file_type`: tipo di file, tra cui regolare, directory, link simbolico, pipe, socket o FIFO;
- `name`: stringa del nome del file, ad esempio `documento.txt`.
### Inode speciali in ext2
- L'**inode 2** è convenzionalmente riservato per la **radice `/`** del file system.
- L'**inode 1** è riservato per la gestione dei blocchi difettosi, detta *bad blocks list*.
- Una nuova directory contiene sempre almeno due voci speciali: `.`, che punta all'inode della directory stessa, e `..`, che punta all'inode del genitore. All'interno della root `/` appena formattata si trova anche la cartella di sistema `lost+found`.

> [!example]- Caso d'esame: funzionamento di ext2 e contenuti completi delle strutture dati — Appello 2017-02-09 (g.1)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2017-02-09-testo-generale.pdf|scritto-2017-02-09 (g.1)]]
>
> **Testo:**
> Una partizione contiene un file system `ext2`. Nella directory radice all'interno della partizione ci sono tre directory: una chiamata `"lost+found"` (quella standard per il controllo di coerenza), una seconda chiamata `"dev"` ed una terza `"dir"`.
> La directory `"dev"` contiene un file speciale a caratteri denominato `"null"` che ha major number `1` e minor number `3`.
> La directory `"dir"` contiene:
> - `"null.phy"` che è un link fisico al file `"null"` della directory `"dev"`.
> - `"null.sym"` è un link simbolico che punta a `"../dev/null"`.
> La directory `"lost+found"` è vuota.
>
> Spiegare come funziona il file system di tipo `ext2` e mostrare il contenuto di tutte le strutture dati relative al caso qui illustrato.
>
> **Soluzione:**
> **Organizzazione di `ext2`**: il blocco 0 è riservato al boot sector, poi la partizione è divisa in *Block Group*. Ogni gruppo contiene copia del **Superblock** (parametri globali: dimensione blocco, numero totale inode/blocchi, ecc.), i **Group Descriptors** (puntatori alle bitmap e alla inode table del gruppo), la **Block Bitmap**, la **Inode Bitmap**, la **Inode Table** (array di inode fissi con permessi, tipo, proprietario, dimensione, `links_count` e i 15 puntatori ai blocchi: 12 diretti + 1 indiretto singolo + 1 doppio + 1 triplo) e i **Data Blocks** (che per le directory contengono sequenze di record `ext2_dir_entry_2`: `inode`, `rec_len`, `name_len`, `file_type`, `name`).
>
> **Contenuto delle strutture dati nel caso illustrato** (ipotizzando inode `11..15` per i nuovi oggetti e `1` blocco dati per ciascuna directory):
> 1. **Inode 2 (`/` — directory radice)**:
>    - Metadati: `type = DIR`, `links_count = 5` (`.` in `/`, `..` in `/`, `..` in `lost+found`, `..` in `dev`, `..` in `dir`), `i_block[0] = B_root`.
>    - Contenuto blocco `B_root` (`ext2_dir_entry_2`):
>      `.` $\to$ `2` | `..` $\to$ `2` | `lost+found` $\to$ `11` (`DIR`) | `dev` $\to$ `12` (`DIR`) | `dir` $\to$ `13` (`DIR`).
> 2. **Inode 11 (`lost+found` — directory vuota)**:
>    - Metadati: `type = DIR`, `links_count = 2` (voce in `/` + propria `.`), `i_block[0] = B_lf`.
>    - Contenuto blocco `B_lf`: `.` $\to$ `11` | `..` $\to$ `2`.
> 3. **Inode 12 (`dev` — directory)**:
>    - Metadati: `type = DIR`, `links_count = 2`, `i_block[0] = B_dev`.
>    - Contenuto blocco `B_dev`: `.` $\to$ `12` | `..` $\to$ `2` | `null` $\to$ `14` (`CHRDEV`).
> 4. **Inode 13 (`dir` — directory)**:
>    - Metadati: `type = DIR`, `links_count = 2`, `i_block[0] = B_dir`.
>    - Contenuto blocco `B_dir`: `.` $\to$ `13` | `..` $\to$ `2` | `null.phy` $\to$ **`14`** (`CHRDEV`, stesso inode di `dev/null`!) | `null.sym` $\to$ `15` (`SYMLINK`).
> 5. **Inode 14 (`dev/null` e `dir/null.phy` — file speciale a caratteri)**:
>    - Metadati: `type = CHRDEV`, `links_count = 2` (referenziato da due directory entry distinte), `size = 0`, nessun blocco dati allocato: la coppia `(major=1, minor=3)` è codificata direttamente in `i_block[0]`.
> 6. **Inode 15 (`dir/null.sym` — link simbolico)**:
>    - Metadati: `type = SYMLINK`, `links_count = 1`, `size = 11` (lunghezza di `"../dev/null"`). Poiché $11 \le 60$ byte (*fast symlink* in `ext2`), la stringa `"../dev/null"` è memorizzata **direttamente nei 60 byte di `i_block[0..14]` dentro l'inode**, senza allocare blocchi dati aggiuntivi.

> [!example]- Caso d'esame: dimensione massima dei file ed efficienza in ext2 — Appelli 2018-05-28 (g.2b), 2019-01-15 (g.2b)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2018-05-28-testo.pdf|scritto-2018-05-28 (g.2b)]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2019-01-15-testo.pdf|scritto-2019-01-15 (g.2b)]]
>
> **Testo:**
> - *2018-05-28 (g.2b)*: Come si calcola la lunghezza massima di un file che si può memorizzare su un file system di tipo `ext2`?
> - *2019-01-15 (g.2b)*: In un file system tipico di UNIX (`ext2/3`, `bffs`, etc) l'accesso diretto è meno efficiente quando il file è di grandi dimensioni. È vero o falso? Perché?
>
> **Soluzione:**
> - **Lunghezza massima (`2018-05-28 g.2b`)**: detta $B$ la dimensione del blocco (es. 1, 2 o 4 KiB) e $P = B / 4$ il numero di puntatori a blocco da 32 bit (4 byte) contenuti in un blocco indice, l'inode possiede $12$ puntatori diretti, $1$ indiretto singolo, $1$ doppio e $1$ triplo. La capacità indirizzabile dall'albero è quindi:
>   $$L_{\max} = (12 + P + P^2 + P^3) \cdot B$$
>   (ad es. per $B = 1\text{ KiB}, P = 256 \implies \approx 16\text{ GiB}$; per $B = 4\text{ KiB}, P = 1024 \implies \approx 4\text{ TiB}$, limitato comunque in `ext2` classico a $2\text{ TiB}$ dal contatore a 32 bit di settori da 512 B `i_blocks` o dalle versioni del kernel/architettura).
> - **Efficienza dell'accesso diretto su file grandi (`2019-01-15 g.2b`)**: **vero.** Per leggere un blocco nei primi $12 \cdot B$ byte basta un singolo accesso al blocco dati tramite i puntatori diretti nell'inode; per offset molto grandi occorre attraversare fino a 1, 2 o **3 blocchi indice indiretti** su disco prima di raggiungere il blocco dati (fino a 4 letture su disco se i blocchi indice non sono in page cache).
# Hard link e link simbolici
| Proprietà | Hard link: `ln file link` | Link simbolico: `ln -s file link` |
| :--- | :--- | :--- |
| **Definizione** | Un nuovo nome o voce di directory associato allo **stesso identico inode** del file originale. | Un nuovo file distinto con un proprio inode, il cui contenuto è la **stringa del percorso** del file bersaglio. |
| **Contatore `st_nlink`** | Incrementa il campo `st_nlink` dell'inode originale. | Non altera il contatore `st_nlink` dell'originale. |
| **Cancellazione originale** | Se si cancella l'originale con `rm file`, i dati rimangono intatti finché `st_nlink > 0`. | Se si cancella l'originale, il link simbolico diventa un **link interrotto**, o *dangling link*. |
| **Limiti** | Non possono puntare a directory, per prevenire cicli, né attraversare diversi file system o partizioni. | Possono puntare a directory e attraversare file system o dischi differenti. |

> [!example]- Caso d'esame: memorizzazione dei link fisici, link count errati e directory UNIX — Appelli 2017-05-29 (g.2a), 2019-02-14 (g.2c), 2019-05-18 (g.2d)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2017-05-29-testo.pdf|scritto-2017-05-29 (g.2a)]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2019-02-14-testo.pdf|scritto-2019-02-14 (g.2c)]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2019-05-18-testo.pdf|scritto-2019-05-18 (g.2d)]]
>
> **Testo:**
> - *2019-05-18 (g.2d)*: Come vengono memorizzati i link fisici in un filesystem?
> - *2019-02-14 (g.2c)*: Qual è il numero di link indicati nell'i-node di una directory di un File System UNIX (`bffs`, `ext2`, ...)? Perché?
> - *2017-05-29 (g.2a)*: Un i-node di un file system tipo `ext2` per un errore riporta un numero di link maggiore del reale. Cosa può succedere se si continua ad usare il file system? (perché?) E se il numero di link errato fosse al contrario inferiore al reale?
>
> **Soluzione:**
> - **Memorizzazione degli hard link (`2019-05-18 g.2d`)**: un link fisico non richiede un nuovo inode né strutture dedicate: è una normale voce di directory (`nome -> numero inode`) che punta allo **stesso identico inode** del file già esistente nello stesso file system, incrementandone `i_links_count` di 1.
> - **Numero di link di una directory (`2019-02-14 g.2c`)**: vale **$2 + k$**, dove $k$ è il numero di sottodirectory dirette contenute al suo interno: `1` link dalla voce con il nome della directory nella directory genitrice (per `/` vale `..` di `/` stessa), `1` link dalla propria voce `.`, più $k$ link provenienti dalle voci `..` presenti dentro ciascuna delle $k$ sottodirectory figlie (una directory vuota ha quindi `links_count = 2`).
> - **Conseguenze di un `links_count` corrotto (`2017-05-29 g.2a`)**:
>   - **Maggiore del reale**: eliminando tutti i nomi del file (`unlink`), il contatore non scende mai a `0`; quindi l'inode e i suoi blocchi dati non vengono mai liberati pur non essendo più raggiungibili da alcuna directory (*space leak / inode orfano*, recuperabile solo con `fsck` in `lost+found`).
>   - **Inferiore del reale (molto più grave)**: cancellando uno dei nomi, il contatore può scendere a **`0` prematuramente** mentre esistono ancora altri link fisici validi nelle directory! Il kernel libera l'inode e i relativi blocchi dati, che possono venire riassegnati a **nuovi file di altri utenti**: chi accede ancora al vecchio nome rimasto leggerà o sovrascriverà i dati di un altro file (corruzione incrociata e violazione di riservatezza).
# Comandi Linux per ispezione e creazione di file system ext2
Durante le esercitazioni di laboratorio e le lezioni pratiche vengono utilizzati comandi mirati per analizzare a basso livello la struttura del disco:
```bash
# 1. Creazione di un disco virtuale sparso (crea solo il descrittore senza allocare blocchi reali)
truncate -s 128k disk

# 2. Ispezione esadecimale del contenuto (il simbolo * indica blocchi identici al precedente)
hexdump -C disk

# 3. Formattazione con file system ext2
/sbin/mkfs.ext2 disk
# Nota: il primo blocco di 1024 byte (blocco 0) è lasciato vuoto per il bootloader/MBR.
# ext2 adotta convenzione Little-Endian.

# 4. Esplorazione interna dei blocchi con lo strumento di laboratorio e2exp
./e2exp disk dump 0x400    # Dump esadecimale del blocco a offset 0x400
./e2exp disk super 0x400   # Decodifica e stampa delle informazioni del Superblock

# 5. Verifica della consistenza e integrità strutturale
/sbin/fsck.ext2 -f disk    # Controlla inode, blocchi liberi, reference count e coerenza
```
# Coerenza e journaling
- Le modifiche al file system, come la creazione di un file, richiedono più scritture correlate: aggiornamento della bitmap dei blocchi, inizializzazione dell'inode e inserimento della voce nella directory.
- Un crash o blackout a metà operazione causa inconsistenza dei metadati.
- **Journaling o *write-ahead logging***:
  - prima di applicare le modifiche alle strutture reali del disco, il sistema operativo scrive le intenzioni in un registro sequenziale circolare detto *journal*;
  - se il sistema crasha, al riavvio è sufficiente leggere il log per completare la transazione tramite *replay* o scartarla se incompleta, evitando scansioni integrali del disco con `fsck`;
  - **limiti**: il journaling garantisce la coerenza logica dei metadati del file system, ma non risolve corruzioni hardware fisiche o errori logici dell'utente, come la cancellazione accidentale.

> [!example]- Caso d'esame: limiti del journaling nella ricostruzione della coerenza — Appelli 2017-07-17 (g.2a), 2018-09-19 (g.2b)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2017-07-17-testo.pdf|scritto-2017-07-17 (g.2a)]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2018-09-19-testo.pdf|scritto-2018-09-19 (g.2b)]]
>
> **Testo:**
> - *2017-07-17 (g.2a)*: La ricostruzione della coerenza mediante tecnica di journaling risolve solo alcuni tipi di incoerenze, quali non vengono gestite?
> - *2018-09-19 (g.2b)*: In quali casi anche utilizzando file system con supporto di journaling si possono perdere informazioni?
>
> **Soluzione:**
> Il journaling garantisce l'atomicità delle transazioni già registrate sul journal, ma si possono comunque perdere dati o avere incoerenze nei seguenti casi:
> 1. **Dati in cache volatile non ancora scritti nel journal** al momento di un blackout/crash (le operazioni in RAM non ancora committate vanno perse, per cui il replay può al più mantenere integro lo stato precedente al commit).
> 2. **Modalità *metadata-only* / *ordered journaling*** (come il default `data=ordered` in `ext3/ext4`): solo i metadati transitano dal journal, quindi i contenuti dei blocchi dati riscritti *in-place* possono risultare troncati, parzialmente aggiornati o contenere vecchi byte se il crash avviene prima del flush dei dati.
> 3. **Danni hardware, bug del kernel/RAM o errori applicativi/utente** (es. settori danneggiati sul disco, sovrascritture logiche errate o `rm` accidentali).
# Architetture RAID
- **RAID 0**, o striping: i dati sono distribuiti su più dischi. Offre massime prestazioni ma nessuna ridondanza: se fallisce un disco si perdono tutti i dati.
- **RAID 1**, o mirroring: i dati sono scritti identici su due o più dischi. Garantisce massima ridondanza e lettura veloce, con capacità utile dimezzata al 50%.
- **RAID 5**, o striping con parità distribuita:
  - richiede un minimo di **3 dischi**;
  - i blocchi di dati e i blocchi di parità, calcolati con XOR, sono distribuiti uniformemente su tutti i dischi;
  - tolleranza: sopravvive al guasto di **1 disco**;
  - capacità utile, dove $N$ è il numero totale di dischi nell'array: $(N - 1) \times \text{dimensione del singolo disco}$.
- **RAID e backup**: il RAID non sostituisce il backup. Offre continuità di servizio hardware tramite resilienza al guasto fisico di un disco, ma replica istantaneamente malware, corruzione logica dei dati o cancellazioni accidentali impartite dall'utente.
# File sorgente di laboratorio

> [!example] Chiamate di sistema per file system e directory
> - [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Laboratorio/C/Davoli/20251113/stat.c|Davoli/stat.c]]: ispezione metadati file e inode con `stat()`.
> - [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Laboratorio/C/Davoli/20251113/lstat.c|Davoli/lstat.c]]: lettura metadati di link simbolici senza seguire il link con `lstat()`.
> - [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Laboratorio/C/Davoli/20251113/chdir.c|Davoli/chdir.c]]: cambio directory corrente del processo.
> - [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Laboratorio/C/Davoli/20251113/execerr.c|Davoli/execerr.c]]: gestione errori su file ed esecuzione.
> - [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Laboratorio/C/Davoli/20251113/codiceProf/stat.c|codiceProf/stat.c]]: codice docente per chiamata `stat`.
> - [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Laboratorio/C/Davoli/20251113/codiceProf/lstat.c|codiceProf/lstat.c]]: codice docente per chiamata `lstat`.
> - [[hole.c|Davoli/hole.c]]: creazione di file sparsi, o *sparse file*, saltando con `lseek()`.
> - [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Laboratorio/C/Davoli/20251127/mycp.c|Davoli/mycp.c]]: implementazione del comando di copia `cp`.
> - [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Laboratorio/C/Davoli/20251127/mysl.c|Davoli/mysl.c]]: gestione e risoluzione di collegamenti simbolici.
> - [[scandir.c|studio/scandir.c]]: scansione e filtraggio di cartelle con `scandir()`.
> - [[elenca_dir.c|studio/elenca_dir.c]]: apertura e lettura directory con `opendir()` e `readdir()`.
> - [[file_sparso.c|studio/file_sparso.c]]: test di allocazione blocchi e buchi sparsi.

---

# Domande d'esame e di ripasso collegate
- [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/Domande/domande_unix_syscall.md|Domande sulle chiamate di sistema UNIX (file system, link, inode, file descriptor)]]
