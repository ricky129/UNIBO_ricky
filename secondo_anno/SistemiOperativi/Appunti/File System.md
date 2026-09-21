[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Sistemi operativi|← Sistemi Operativi]]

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

## File di codice sorgente collegati

> [!example] Chiamate di sistema per File System e Direttori
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/C/Davoli/20251113/stat.c|Davoli/stat.c]] — Ispezione metadati file e inode con stat
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/C/Davoli/20251113/lstat.c|Davoli/lstat.c]] — Lettura metadati di symbolic link con lstat
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/C/Davoli/20251113/chdir.c|Davoli/chdir.c]] — Cambio directory corrente del processo
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/C/Davoli/20251113/execerr.c|Davoli/execerr.c]] — Gestione errori su file ed esecuzione
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/C/Davoli/20251113/codiceProf/stat.c|codiceProf/stat.c]] — Codice docente per chiamata stat
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/C/Davoli/20251113/codiceProf/lstat.c|codiceProf/lstat.c]] — Codice docente per chiamata lstat
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/C/Davoli/20251113/codiceProf/chdir.c|codiceProf/chdir.c]] — Codice docente per chiamata chdir
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/C/Davoli/20251113/codiceProf/execerr.c|codiceProf/execerr.c]] — Codice docente per gestione errori di exec
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/C/Davoli/20251127/hole.c|Davoli/hole.c]] — Creazione di buchi (file sparsi / sparse file) con lseek
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/C/Davoli/20251127/mycp.c|Davoli/mycp.c]] — Implementazione personalizzata del comando cp
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/C/Davoli/20251127/mysl.c|Davoli/mysl.c]] — Gestione e risoluzione di collegamenti simbolici
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/C/Davoli/mysl.c|C/Davoli/mysl.c]] — Codice symlink alternativo
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/studio/mycp.c|studio/mycp.c]] — Copia di file con buffer e controlli syscall
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/studio/scandir.c|studio/scandir.c]] — Scansione e filtraggio di cartelle con scandir
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/studio/elenca_dir.c|studio/elenca_dir.c]] — Apertura e lettura directory con opendir e readdir
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/studio/file_sparso.c|studio/file_sparso.c]] — Test di allocazione blocchi e file sparsi