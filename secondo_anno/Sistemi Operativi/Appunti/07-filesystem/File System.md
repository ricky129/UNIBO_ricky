[[Indice|← Sistemi Operativi]]
# Struttura di un disco
Un disco è diviso in una o più **partizioni**, porzioni indipendenti del disco che possono ospitare file system distinti. Il primo settore dei dischi è il **Master Boot Record**, o MBR:
- è utilizzato per fare il boot del sistema;
- contiene la **partition table**, o tabella delle partizioni;
- contiene l'indicazione della partizione attiva.
Al boot, il MBR viene letto ed eseguito per caricare ed eseguire il **boot block**, ossia il primo settore di ogni partizione, che a sua volta carica ed esegue il sistema operativo. Il **superblock** contiene informazioni sul tipo di file system e sui parametri fondamentali della sua organizzazione.
![[Pasted image 20261123105625.png]]
![[Pasted image 20261123105825.png]]
# Metodi di allocazione
Il file system è il sottosistema del SO incaricato di gestire la memorizzazione persistente di file e directory sui dispositivi di memoria secondaria.
## Allocazione contigua
- I file occupano un insieme di blocchi fisici contigui su disco.
- **Vantaggi**: prestazioni eccezionali sia in accesso sequenziale sia in accesso diretto; tempo di seek della testina ridotto al minimo.
- **Svantaggi**: grave frammentazione esterna e difficoltà nell'estendere le dimensioni di un file in scrittura dinamica.
- **Casi d'uso ideali**: supporti a sola lettura, come CD-ROM, DVD o immagini ISO, oppure streaming continuo di file multimediali immutabili.
## Allocazione concatenata e File Allocation Table
- Ciascun blocco di dati contiene un puntatore al blocco successivo della catena.
- **Problema originario**: l'accesso diretto richiede di scorrere tutti i blocchi su disco, causando molteplici seek lenti.
- **Soluzione FAT**:
  - i puntatori tra blocchi vengono estratti e centralizzati in una tabella detta **File Allocation Table**, o FAT, che può essere mantenuta in cache nella RAM;
  - la directory memorizza solo il numero del primo blocco del file;
  - per scorrere la sequenza dei blocchi di un file, il SO naviga la tabella FAT: ciascuna cella indica il blocco successivo fino a un terminatore speciale, come `0xFF` o `EOF`, mentre un valore dedicato come `0x00` indica un blocco libero.

> [!example] Esercizio d'esame: analisi della tabella FAT, appello 2024-05-29
> Data una tabella di allocazione FAT:
> - se il **File A** inizia nel blocco `05`: consultando la cella `05`, troviamo il valore `01`; andando alla cella `01`, troviamo `FF` come terminatore. Dunque il file A è composto dai blocchi `[05, 01]`.
> - se il **File C** ha quattro blocchi prima del terminatore: per ricostruirlo si parte dal puntatore di directory e si segue la catena di indici saltando di cella in cella fino a `FF`.
> - **Inconsistenze e anomalie**:
>   - una cella con blocco occupato ma non raggiungibile da nessuna directory, ad esempio `0E`, è un **blocco orfano** e causa spazio perso;
>   - un blocco che punta a sé stesso o una catena ciclica rappresenta un grave **errore strutturale** da loop infinito.

## Allocazione indicizzata e struttura di ext2
Nei sistemi UNIX e Linux, ad esempio `ext2`, `ext3` ed `ext4`, ogni file o directory è rappresentato da una struttura dati fissa su disco chiamata **inode**, ossia *index node*.
### Architettura dell'inode
L'inode contiene tutti i metadati del file: proprietario UID, gruppo GID, permessi `rwx`, timestamp di accesso e modifica, dimensione in byte e conteggio link `st_nlink`. Il nome del file risiede invece nella directory genitrice.
La mappatura dei blocchi dati in un inode ext2 standard è strutturata a più livelli:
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
# Hard link e link simbolici
| Proprietà | Hard link: `ln file link` | Link simbolico: `ln -s file link` |
| :--- | :--- | :--- |
| **Definizione** | Un nuovo nome o voce di directory associato allo **stesso identico inode** del file originale. | Un nuovo file distinto con un proprio inode, il cui contenuto è la **stringa del percorso** del file bersaglio. |
| **Contatore `st_nlink`** | Incrementa il campo `st_nlink` dell'inode originale. | Non altera il contatore `st_nlink` dell'originale. |
| **Cancellazione originale** | Se si cancella l'originale con `rm file`, i dati rimangono intatti finché `st_nlink > 0`. | Se si cancella l'originale, il link simbolico diventa un **link interrotto**, o *dangling link*. |
| **Limiti** | Non possono puntare a directory, per prevenire cicli, né attraversare diversi file system o partizioni. | Possono puntare a directory e attraversare file system o dischi differenti. |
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
