[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
/*
 * Questo programma mostra le informazioni su un file, specificato come argomento.
 * Usa la system call lstat(), che è simile a stat() ma se il file è un
 * link simbolico, lstat() ritorna informazioni sul link stesso, non sul
 * file a cui punta.
 */
#include <stdio.h>
#include <unistd.h>
#include <errno.h>
#include <stdlib.h>
#include <sys/stat.h>

int main(int argc, char *argv[]) {
	struct stat buf; // Struttura per memorizzare le informazioni sul file
	/*
	 * lstat() prende come argomenti il percorso del file e un puntatore
	 * alla struttura stat. Ritorna 0 in caso di successo, -1 in caso di errore.
	 */
	int err = lstat(argv[1], &buf);
	if (err == -1) {
		perror("lstat");
		exit(255);
	}
	printf("nlink %d\n", buf.st_nlink);
	printf("uid %d\n", buf.st_uid);
	printf("gid %d\n", buf.st_gid);
	printf("perm %o\n", buf.st_mode & 07777); /*0xfff*/
	/*
	 * Lo switch controlla il tipo di file. S_IFMT è una maschera per
	 * estrarre il tipo di file da st_mode.
	 */
	switch (buf.st_mode & S_IFMT) {
		case S_IFBLK:  printf("block device\n");            break;
		case S_IFCHR:  printf("character device\n");        break;
		case S_IFDIR:  printf("directory\n");               break;
		case S_IFIFO:  printf("FIFO/pipe\n");               break;
		case S_IFLNK:  printf("symlink\n");                 break;
		case S_IFREG:  printf("regular file\n");            break;
		case S_IFSOCK: printf("socket\n");                  break;
		default:       printf("unknown?\n");                break;
	}

}

```
