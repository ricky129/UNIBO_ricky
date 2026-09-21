[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
#include <stdio.h>
#include <unistd.h>
#include <errno.h>
#include <stdlib.h>
#include <sys/stat.h> // Contiene le definizioni per la system call stat

int main(int argc, char *argv[]) {
	/*
	 * Questo programma mostra le informazioni su un file, specificato come argomento.
	 * Usa la system call lstat(), che è simile a stat() ma se il file è un
	 * link simbolico, lstat() ritorna informazioni sul link stesso, non sul
	 * file a cui punta.
	 */

	struct stat buf; // Struttura per memorizzare le informazioni sul file

	/*
	 * lstat() prende come argomenti il percorso del file e un puntatore
	 * alla struttura stat. Ritorna 0 in caso di successo, -1 in caso di errore.
	 */
	int err = lstat(argv[1], &buf);
	if (err == -1) {
		perror("lstat"); // Stampa un messaggio di errore se lstat() fallisce
		exit(255);
	}

	/*
	 * Stampa alcune delle informazioni contenute nella struttura stat.
	 */
	printf("nlink %d\n", buf.st_nlink); // Numero di hard link
	printf("uid %d\n", buf.st_uid);     // User ID del proprietario
	printf("gid %d\n", buf.st_gid);     // Group ID del proprietario
	printf("perm %o\n", buf.st_mode & 07777); // Permessi in formato ottale. la parte `& 07777` serve per mostrare solo i bit relativi ai permessi

	/*
	 * Lo switch controlla il tipo di file. S_IFMT è una maschera per
	 * estrarre il tipo di file da st_mode.
	 */
	switch (buf.st_mode & S_IFMT) {
		case S_IFBLK:  printf("block device\n");            break; // Dispositivo a blocchi
		case S_IFCHR:  printf("character device\n");        break; // Dispositivo a caratteri
		case S_IFDIR:  printf("directory\n");               break; // Directory
		case S_IFIFO:  printf("FIFO/pipe\n");               break; // FIFO o pipe
		case S_IFLNK:  printf("symlink\n");                 break; // Link simbolico
		case S_IFREG:  printf("regular file\n");            break; // File regolare
		case S_IFSOCK: printf("socket\n");                  break; // Socket
		default:       printf("unknown?\n");                break; // Sconosciuto
	}

}

```
