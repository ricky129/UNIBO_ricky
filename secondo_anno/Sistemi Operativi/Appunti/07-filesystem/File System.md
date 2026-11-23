[[Indice|← Sistemi Operativi]]

# Struttura di un disco
un disco è diviso in una o piu **partizioni**, porzioni indipendenti del disco che possono ospitare file system distinti. il primo settore di ogni partizione è il boot block, che carica il sistema operativo e lo esegue. il primo settore dei dischi il cosiddetto **master boot record** (MBR), il quale carica i boot blocks.
+ & utilizzato per fare il boot del sistema
+ contiene la **partition table** (tabella delle partizioni)
+ contiene l'indicazione della partizione attiva
al boot, il MBR viene letto ed eseguito.
![[Pasted image 20261123105625.png]]
![[Pasted image 20261123105825.png]]
## 1. Fondamenti e Metodi di Allocazione
Il File System è il sottosistema del SO incaricato di gestire la memorizzazione persistente di file e directory sui dispositivi di memoria secondaria.
### 1. Allocazione Contigua
- I file occupano un insieme di blocchi fisici contigui su disco.
- **Vantaggi**: Prestazioni eccezionali sia in accesso sequenziale che diretto; tempo di seek della testina ridotto al minimo.
- **Svantaggi**: Grave frammentazione esterna; difficoltà nell'estendere le dimensioni di un file in scrittura dinamica.
- **Casi d'uso ideali**: Supporti a sola lettura (CD-ROM, DVD, ISO) o streaming continuo di file multimediali immutabili.
### 2. Allocazione Concatenata e File Allocation Table (FAT)
- Ciascun blocco di dati contiene un puntatore al blocco successivo della catena.
- **Problema originario**: L'accesso diretto richiede di scorrere tutti i blocchi su disco (molteplici seek lenti).
- **Soluzione FAT**:
  - I puntatori tra blocchi vengono estratti e centralizzati in una tabella risiedente in memoria RAM: la **FAT (File Allocation Table)**.
  - La directory memorizza solo il numero del primo blocco del file.
  - Per scorrere la sequenza dei blocchi di un file, il SO naviga la tabella FAT in RAM: ciascuna cella indica il blocco successivo, fino a un terminatore speciale (es. `0xFF` o `EOF`). Un valore speciale (es. `0x00`) indica blocco libero.

> [!example] Esercizio d'Esame: Analisi della tabella FAT (Appello 2024-05-29)
> Data una tabella di allocazione FAT:
> - Se il **File A** inizia nel blocco `05`: consultando la cella `05`, troviamo il valore `01`. Andando alla cella `01`, troviamo `FF` (terminatore). Dunque il file A è composto dai blocchi: `[05, 01]`.
> - Se il **File C** ha quattro blocchi prima del terminatore: per ricostruirlo si parte dal puntatore di directory e si segue la catena di indici saltando di cella in cella fino a `FF`.
> - **Inconsistenze e anomalie**:
>   - Una cella con blocco occupato ma non raggiungibile da nessuna directory (es. `0E`) è un **blocco orfano** (spazio perso).
>   - Un blocco che punta a sé stesso (o una catena ciclica) è un grave **errore strutturale** (loop infinito).

---

## 2. Allocazione Indicizzata e Struttura di ext2 (Inode Unix)

Nei sistemi Unix e Linux (es. `ext2`, `ext3`, `ext4`), ogni file o directory è rappresentato da una struttura dati fissa su disco chiamata **inode (index node)**.

### Architettura dell'Inode
L'inode contiene tutti i metadati del file (proprietario UID, gruppo GID, permessi rwx, timestamp di accesso/modifica, dimensione in byte, conteggio link `st_nlink`) eccetto il nome del file (che risiede nella directory genitrice).

La mappatura dei blocchi dati in un inode ext2 standard è strutturata a più livelli:
1. **12 Puntatori Diretti**: puntano direttamente ai primi 12 blocchi dati del file. Ideale per file piccoli.
2. **1 Puntatore Indiretto Singolo**: punta a un blocco su disco che contiene un array di puntatori a blocchi dati.
3. **1 Puntatore Indiretto Doppio**: punta a un blocco di puntatori, ciascuno dei quali punta a un blocco di puntatori dati.
4. **1 Puntatore Indiretto Triplo**: albero a 3 livelli per supportare file di grandi dimensioni.

### Struttura della Directory: `ext2_dir_entry_2`
Una directory in ext2 è un file speciale contenente una lista di voci di tipo `ext2_dir_entry_2`:
- `inode`: numero dell'inode del file o sottodirectory;
- `rec_len`: lunghezza in byte della voce di directory (permette voci a lunghezza variabile);
- `name_len`: lunghezza in caratteri del nome del file;
- `file_type`: tipo di file (regolare, directory, link simbolico, pipe, socket, fifo...);
- `name`: stringa del nome del file (es. `documento.txt`).

**Convenzione Inode speciali in ext2**:
- L'**inode 2** è convenzionalmente riservato per la **radice (`/`)** del file system.
- L'**inode 1** è riservato per la gestione dei blocchi difettosi (*bad blocks list*).
- Una nuova directory contiene sempre almeno due voci speciali: `.` (punta all'inode della directory stessa) e `..` (punta all'inode del genitore). All'interno della root `/` appena formattata, si trova anche la cartella di sistema `lost+found`.

---

## 3. Link Fisici (Hard Link) vs Link Simbolici (Soft/Symbolic Link)

| Proprietà | Hard Link (`ln file link`) | Soft/Symbolic Link (`ln -s file link`) |
| :--- | :--- | :--- |
| **Definizione** | Un nuovo nome (voce di directory) associato allo **stesso identico inode** del file originale. | Un nuovo file distinto con un proprio inode, il cui contenuto è la **stringa del percorso** del file bersaglio. |
| **Contatore `st_nlink`** | Incrementa il campo `st_nlink` dell'inode originale. | Non altera il contatore `st_nlink` dell'originale. |
| **Cancellazione originale** | Se si cancella l'originale (`rm file`), i dati rimangono intatti finché `st_nlink > 0`. | Se si cancella l'originale, il symlink diventa un **link interrotto (dangling link)**. |
| **Limiti** | Non possono puntare a directory (per prevenire cicli) né attraversare diversi file system/partizioni. | Possono puntare a directory e attraversare file system/dischi differenti. |

---

## 4. Comandi Pratici Linux per Ispezione e Creazione File System ext2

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

---

## 5. Coerenza, Journaling e Affidabilità RAID

### Coerenza del File System e Crash Consistency
- Le modifiche al file system (es. creazione di un file) richiedono più scritture correlate: aggiornamento della bitmap dei blocchi, inizializzazione dell'inode e inserimento della voce nella directory.
- Un crash o blackout a metà operazione causa inconsistenza dei metadati.
- **Journaling (Write-Ahead Logging)**:
  - Prima di applicare le modifiche alle strutture reali del disco, il sistema operativo scrive le intenzioni in un registro sequenziale circolare (il *Journal*).
  - Se il sistema crasha, al riavvio è sufficiente leggere il log per completare la transazione (*replay*) o scartarla se incompleta, evitando scansioni integrali del disco con `fsck`.
  - **Limiti**: Il journaling garantisce la coerenza logica dei metadati del file system, ma non risolve corruzioni hardware fisiche o errori logici dell'utente (es. cancellazione accidentale).

### Architetture di Dischi Ridondanti (RAID)
- **RAID 0 (Striping)**: I dati sono distribuiti su più dischi. Massime prestazioni, nessuna ridondanza (se fallisce un disco si perdono tutti i dati).
- **RAID 1 (Mirroring)**: I dati sono scritti identici su due o più dischi. Massima ridondanza e lettura veloce, capacità utile dimezzata (50%).
- **RAID 5 (Striping con Parità Distribuita)**:
  - Richiede un minimo di **3 dischi**.
  - I blocchi di dati e i blocchi di parità (calcolati con XOR) sono distribuiti uniformemente su tutti i dischi.
  - Tolleranza: sopravvive al guasto di **1 disco**.
  - Capacità utile: $(N - 1) \times \text{dimensione del singolo disco}$.
- **Principio fondamentale d'esame**: **Il RAID non sostituisce mai il backup!**
  - Il RAID offre continuità di servizio hardware (resilienza al guasto fisico di un disco), ma replica istantaneamente malware, corruzione logica dei dati o cancellazioni accidentali impartite dall'utente.

---

## 6. File di Codice Sorgente Collegati (Laboratorio)

> [!example] Chiamate di sistema per File System e Direttori
> - [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Laboratorio/C/Davoli/20251113/stat.c|Davoli/stat.c]] — Ispezione metadati file e inode con `stat()`.
> - [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Laboratorio/C/Davoli/20251113/lstat.c|Davoli/lstat.c]] — Lettura metadati di symbolic link senza seguire il link con `lstat()`.
> - [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Laboratorio/C/Davoli/20251113/chdir.c|Davoli/chdir.c]] — Cambio directory corrente del processo.
> - [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Laboratorio/C/Davoli/20251113/execerr.c|Davoli/execerr.c]] — Gestione errori su file ed esecuzione.
> - [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Laboratorio/C/Davoli/20251113/codiceProf/stat.c|codiceProf/stat.c]] — Codice docente per chiamata stat.
> - [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Laboratorio/C/Davoli/20251113/codiceProf/lstat.c|codiceProf/lstat.c]] — Codice docente per chiamata lstat.
> - [[hole.c|Davoli/hole.c]] — Creazione di file sparsi (*sparse file*) saltando con `lseek()`.
> - [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Laboratorio/C/Davoli/20251127/mycp.c|Davoli/mycp.c]] — Implementazione del comando di copia `cp`.
> - [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Laboratorio/C/Davoli/20251127/mysl.c|Davoli/mysl.c]] — Gestione e risoluzione di collegamenti simbolici.
> - [[scandir.c|studio/scandir.c]] — Scansione e filtraggio di cartelle con `scandir()`.
> - [[elenca_dir.c|studio/elenca_dir.c]] — Apertura e lettura directory con `opendir()` e `readdir()`.
> - [[file_sparso.c|studio/file_sparso.c]] — Test di allocazione blocchi e buchi sparsi.
