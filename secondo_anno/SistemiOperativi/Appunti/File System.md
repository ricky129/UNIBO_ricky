Date: April 15, 2026
Prof: Davoli
Created by: Riccardo Marchesini
Last updated time: April 15, 2026 12:25 PM

**`truncate -s 128k disk`** crea solo il descrittore di un file da 128k.

**`hexdump -C disk`** mostra il contenuto in esadecimale di un file. * vuol dire “come la riga precedente”.

**`/sbin/mkfs.ext2 disk`** crea un file system ext2 sul file disk. Rifacendo hexdump mostra del contenuto mentre prima mostrava solo zeri. Il primo blocco è tutto a zero.

ext2 è little endian. Sul sito del corso pdf sulla creazione di un file system.

**`./e2exp disk dump 0x400`** mostra il contenuto (in esadecimale) del blocco 400.

**`./e2exp disk super 0x400`** mostra le informazioni sul blocco e sul suo file system in generale.

L’inode di radice è il secondo, il primo è per creare un finto file per metterci le aree danneggiate del disco. A creazione root contiene la directory `lost+found`, `.` e `..`. In questo caso `.` e `..` puntano alla directory stessa.

La struttura di una ext2_dir_entry_2 contiene:

- inode number;
- directory entry length;
- lunghezza del nome;
- ytipo di file;
- file name.

**`/sbin/fsck.ext2 -f disk`** controlla lo stato di un fs, come inode, blocchi, dimensioni, struttura delle directory, collegamenti tra le directory, reference counts, eccetera.