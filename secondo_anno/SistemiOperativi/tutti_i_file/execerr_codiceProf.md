[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
/*
 * Questo programma esegue un comando passato come argomento.
 * Se il comando non può essere eseguito, stampa un messaggio di errore.
 */
#include <stdio.h>
#include <unistd.h>
#include <errno.h>
#include <stdlib.h>

int main(int argc, char *argv[]) {
	/*
	 * execvp cerca il comando nelle directory specificate dalla
	 * variabile d'ambiente PATH.
	 */
	execvp(argv[1],&argv[1]);
	/*
	 * Se execvp ritorna, significa che si è verificato un errore.
	 * perror stampa un messaggio di errore corrispondente al valore
	 * di errno.
	 */
	perror("execerr");
	exit(1);
}

```
