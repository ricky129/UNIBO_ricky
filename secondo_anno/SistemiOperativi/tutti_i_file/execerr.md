[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
#include <stdio.h>
#include <unistd.h>
#include <errno.h>
#include <stdlib.h>

int main(int argc, char *argv[]) {
	/*
	 * questo programma è un lanciatore, che non crea un
	 * sottoprocesso ma lancia quello che è passato come
	 * parametro. Ritorna il codice di errore del comando.
	 */
	execvp(argv[1],&argv[1]);
	/**
	 * ENOENT è un errore che indica che il comando non è
	 * stato trovato (errore numero 13).
	 */
	/*
	 * perror crea su sterr l'errore leggibile agli umani.
	 */
	perror("execerr");
	exit(1);
}

```
